import os
import pandas as pd
from sklearn.metrics import ndcg_score
from src.search import search
from src.search_semantico import search_semantico

KS = [5, 10, 15, 25, 50]
MODELOS_BASE = {
    "minilm6": ("all-MiniLM-L6-v2", "embedding_minilm6"),
    "minilm12": ("all-MiniLM-L12-v2", "embedding_minilm12"),
    "mpnet": ("all-mpnet-base-v2", "embedding_mpnet"),
    "distilroberta": ("all-distilroberta-v1", "embedding_distilroberta"),
}
DIRETORIO_RESULTADOS = "results/ndcg_baseline"


def avaliar_wands_bm25():
    queries = pd.read_csv("data/raw/wands/query.csv", sep="\t")
    labels = pd.read_csv("data/raw/wands/label.csv", sep="\t")
    relevancia = {"Exact": 2, "Partial": 1, "Irrelevant": 0}
    labels["relevancia"] = labels["label"].map(relevancia)
    linhas = []
    for _, q in queries.iterrows():
        resultados = search("wands", q["query"], tamanho=max(KS))
        if not resultados:
            continue
        julgamentos = labels[labels["query_id"] == q["query_id"]].groupby("product_id")["relevancia"].max()
        y_true = [int(julgamentos.get(r["_source"]["id"], 0)) for r in resultados]
        y_score = [r["_score"] for r in resultados]
        for k in KS:
            linhas.append({"query_id": q["query_id"], "k": k, "ndcg": ndcg_score([y_true], [y_score], k=k)})
    return pd.DataFrame(linhas)


def avaliar_wands_semantico(modelo_nome, campo_embedding):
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


def avaliar_home_depot_bm25():
    df = pd.read_parquet("data/raw/home_depot/data/train-00000-of-00001-9de242b7603049c1.parquet")
    linhas = []
    for query_id, (query_text, grupo) in enumerate(df.groupby("query")):
        resultados = search("home_depot", query_text, tamanho=max(KS))
        if len(resultados) < 2:
            continue
        julgamentos = grupo.groupby("entity_id")["relevance"].max()
        y_true = [float(julgamentos.get(r["_source"]["id"], 0)) for r in resultados]
        y_score = [r["_score"] for r in resultados]
        for k in KS:
            linhas.append({"query_id": query_id, "k": k, "ndcg": ndcg_score([y_true], [y_score], k=k)})
    return pd.DataFrame(linhas)


def avaliar_home_depot_semantico(modelo_nome, campo_embedding):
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


def avaliar_todos():
    os.makedirs(DIRETORIO_RESULTADOS, exist_ok=True)

    tarefas = [
        ("wands", "bm25", lambda: avaliar_wands_bm25()),
        ("home_depot", "bm25", lambda: avaliar_home_depot_bm25()),
    ]
    for modelo_base, (modelo_nome, campo_embedding) in MODELOS_BASE.items():
        tarefas.append(("wands", modelo_base, lambda mn=modelo_nome, ce=campo_embedding: avaliar_wands_semantico(mn, ce)))
        tarefas.append(("home_depot", modelo_base, lambda mn=modelo_nome, ce=campo_embedding: avaliar_home_depot_semantico(mn, ce)))

    for fonte, condicao, avaliador in tarefas:
        caminho_saida = os.path.join(DIRETORIO_RESULTADOS, f"{fonte}_{condicao}.csv")
        if os.path.exists(caminho_saida):
            print(f"Já avaliado, pulando: {fonte}_{condicao}")
            continue
        print(f"Avaliando {fonte}_{condicao}...")
        df = avaliador()
        df["fonte"] = fonte
        df["condicao"] = condicao
        df.to_csv(caminho_saida, index=False)
        medias = df.groupby("k")["ndcg"].mean()
        for k, valor in medias.items():
            print(f"  nDCG@{k}: {valor:.4f}")

    todos_csvs = [pd.read_csv(os.path.join(DIRETORIO_RESULTADOS, arq))
                  for arq in sorted(os.listdir(DIRETORIO_RESULTADOS)) if arq.endswith(".csv")]
    tudo = pd.concat(todos_csvs, ignore_index=True)
    tudo.to_csv("results/ndcg_baseline_por_query.csv", index=False)
    resumo = tudo.groupby(["fonte", "condicao", "k"])["ndcg"].mean().reset_index()
    resumo.to_csv("results/ndcg_baseline_resumo.csv", index=False)
    print("\nResumo salvo em results/ndcg_baseline_resumo.csv")


if __name__ == "__main__":
    avaliar_todos()
