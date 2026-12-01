import argparse
import csv
import json
import os

from anthropic import Anthropic
from dotenv import load_dotenv

from src.few_shot_examples import SYSTEM_PROMPT, FEW_SHOT_PRODUCT_IDS
from src.one_shot_example import build_messages_one_shot
from src.standardize import standardize_wands, standardize_home_depot

load_dotenv()

MODELO = "claude-haiku-5-5"
ARQUIVO_SAIDA = "data/synthetic/queries_claude_full_oneshot.csv"
ARQUIVO_BATCH_IDS = "data/synthetic/.batch_ids_oneshot.json"
COLUNAS = ["id", "title", "description", "source", "query_sintetica"]
TAMANHO_MAX_LOTE = 10000


def iterar_produtos():
    for produto in standardize_wands():
        if produto["id"] in FEW_SHOT_PRODUCT_IDS:
            continue
        yield produto
    for produto in standardize_home_depot():
        yield produto


def montar_lotes():
    lote_atual = []
    for produto in iterar_produtos():
        lote_atual.append(produto)
        if len(lote_atual) == TAMANHO_MAX_LOTE:
            yield lote_atual
            lote_atual = []
    if lote_atual:
        yield lote_atual


def enviar_lotes():
    cliente = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    batch_ids = []

    for i, lote in enumerate(montar_lotes()):
        requisicoes = [
            {
                "custom_id": f"{produto['source']}_{produto['id']}",
                "params": {
                    "model": MODELO,
                    "max_tokens": 30,
                    "system": SYSTEM_PROMPT,
                    "messages": build_messages_one_shot(produto["title"], produto["description"]),
                },
            }
            for produto in lote
        ]

        batch = cliente.messages.batches.create(requests=requisicoes)
        print(f"Lote {i+1}: {len(requisicoes)} produtos, batch_id={batch.id}")
        batch_ids.append({"batch_id": batch.id, "tamanho": len(requisicoes), "baixado": False})

    with open(ARQUIVO_BATCH_IDS, "w", encoding="utf-8") as f:
        json.dump(batch_ids, f, indent=2)

    print(f"\n{len(batch_ids)} lotes enviados. IDs salvos em {ARQUIVO_BATCH_IDS}")
    print("Rode com --fetch periodicamente pra verificar e baixar os resultados prontos.")


def mapa_produtos():
    return {f"{p['source']}_{p['id']}": p for p in iterar_produtos()}


def buscar_resultados():
    if not os.path.exists(ARQUIVO_BATCH_IDS):
        print("Nenhum lote enviado ainda. Rode primeiro sem --fetch.")
        return

    with open(ARQUIVO_BATCH_IDS, encoding="utf-8") as f:
        batch_ids = json.load(f)

    cliente = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    produtos = mapa_produtos()

    os.makedirs("data/synthetic", exist_ok=True)
    arquivo_novo = not os.path.exists(ARQUIVO_SAIDA)

    with open(ARQUIVO_SAIDA, "a", newline="", encoding="utf-8") as f_saida:
        escritor = csv.DictWriter(f_saida, fieldnames=COLUNAS)
        if arquivo_novo:
            escritor.writeheader()

        for item in batch_ids:
            if item["baixado"]:
                continue

            status = cliente.messages.batches.retrieve(item["batch_id"])
            print(f"Lote {item['batch_id']}: status={status.processing_status}")

            if status.processing_status != "ended":
                continue

            falhas = 0
            for resultado in cliente.messages.batches.results(item["batch_id"]):
                produto = produtos.get(resultado.custom_id)
                if produto is None or resultado.result.type != "succeeded":
                    continue

                texto = next(
                    (bloco.text for bloco in resultado.result.message.content
                     if bloco.type == "text"),
                    None,
                )
                if texto is None:
                    falhas += 1
                    print(f"Sem texto na resposta: {resultado.custom_id} (pulando)")
                    continue

                escritor.writerow({
                    "id": produto["id"],
                    "title": produto["title"],
                    "description": produto["description"],
                    "source": produto["source"],
                    "query_sintetica": texto.strip(),
                })

            if falhas:
                print(f"{falhas} produtos sem resposta de texto nesse lote (pulados).")

            item["baixado"] = True

    with open(ARQUIVO_BATCH_IDS, "w", encoding="utf-8") as f:
        json.dump(batch_ids, f, indent=2)

    print("Resultados salvos (lotes já finalizados).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()

    if args.fetch:
        buscar_resultados()
    else:
        enviar_lotes()