import os

import pandas as pd
from sklearn.metrics import ndcg_score

from src.search_semantico import search_semantico

KS = [5, 10, 15, 25, 50]

CONDICOES = ["claude_few", "claude_one", "qwen_few", "qwen_one"]
MODELOS_BASE = ["minilm6", "minilm12", "mpnet", "distilroberta"]

DIRETORIO_RESULTADOS = "results/ndcg_finetuned"


def avaliar_wands(modelo_nome, campo_embedding):
    queries = pd.read_csv("data/raw/wands/query.csv", sep="\t")
    labels = pd.read_csv("data/raw/wands/label.csv", sep="\t")

    relevancia = {"Exact": 2, "Partial": 1, "Irrelevant": 0}
    labels["relevancia"] = labels["label"].map(relevancia)

    linhas = []
    for _, q in queries.iterrows():
        resultados = search_semantico("wands", q["query"], modelo_nome, campo_embedding, k=max(KS))
        if not resultados:
            continue

        julgamentos = labels[labels["query_id"] == q["query_id"]].groupby("product_id")["relevancia"].max()
        y_true = [int(julgamentos.get(r["_source"]["id"], 0)) for r in resultados]
        y_score = [r["_score"] for r in resultados]

        for k in KS:
            linhas.append({"query_id": q["query_id"], "k": k, "ndcg": ndcg_score([y_true], [y_score], k=k)})

    return pd.DataFrame(linhas)


def avaliar_home_depot(modelo_nome, campo_embedding):
    df = pd.read_parquet("data/raw/home_depot/data/train-00000-of-00001-9de242b7603049c1.parquet")

    linhas = []
    for query_id, (query_text, grupo) in enumerate(df.groupby("query")):
        resultados = search_semantico("home_depot", query_text, modelo_nome, campo_embedding, k=max(KS))
        if len(resultados) < 2:
            continue

        julgamentos = grupo.groupby("entity_id")["relevance"].max()
        y_true = [float(julgamentos.get(r["_source"]["id"], 0)) for r in resultados]
        y_score = [r["_score"] for r in resultados]

        for k in KS:
            linhas.append({"query_id": query_id, "k": k, "ndcg": ndcg_score([y_true], [y_score], k=k)})

    return pd.DataFrame(linhas)


AVALIADORES = {
    "wands": avaliar_wands,
    "home_depot": avaliar_home_depot,
}


def avaliar_todos():
    os.makedirs(DIRETORIO_RESULTADOS, exist_ok=True)

    for fonte, avaliador in AVALIADORES.items():
        for condicao in CONDICOES:
            for modelo_base in MODELOS_BASE:
                nome_combo = f"{fonte}_{condicao}_{modelo_base}"
                caminho_saida = os.path.join(DIRETORIO_RESULTADOS, f"{nome_combo}.csv")

                if os.path.exists(caminho_saida):
                    print(f"Já avaliado, pulando: {nome_combo}")
                    continue

                modelo_path = f"models/finetuned/{nome_combo}"
                campo_embedding = f"embedding_finetuned_{condicao}_{modelo_base}"

                print(f"Avaliando {nome_combo}...")
                df = avaliador(modelo_path, campo_embedding)
                df["fonte"] = fonte
                df["condicao"] = condicao
                df["modelo_base"] = modelo_base
                df.to_csv(caminho_saida, index=False)

                medias = df.groupby("k")["ndcg"].mean()
                for k, valor in medias.items():
                    print(f"  nDCG@{k}: {valor:.4f}")

    todos_csvs = [
        pd.read_csv(os.path.join(DIRETORIO_RESULTADOS, arq))
        for arq in sorted(os.listdir(DIRETORIO_RESULTADOS))
        if arq.endswith(".csv")
    ]
    tudo = pd.concat(todos_csvs, ignore_index=True)
    tudo.to_csv("results/ndcg_finetuned_por_query.csv", index=False)

    resumo = tudo.groupby(["fonte", "condicao", "modelo_base", "k"])["ndcg"].mean().reset_index()
    resumo.to_csv("results/ndcg_finetuned_resumo.csv", index=False)
    print("\nResumo salvo em results/ndcg_finetuned_resumo.csv")


if __name__ == "__main__":
    avaliar_todos()