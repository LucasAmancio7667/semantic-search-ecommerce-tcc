import pandas as pd

ARQUIVOS_SINTETICOS = {
    "claude_few": "data/synthetic/queries_claude_full.csv",
    "claude_one": "data/synthetic/queries_claude_full_oneshot.csv",
    "qwen_few": "data/synthetic/queries_qwen_full.csv",
    "qwen_one": "data/synthetic/queries_qwen_full_oneshot.csv",
}

FONTES = ["wands", "home_depot"]


def carregar_queries_reais(fonte):
    if fonte == "wands":
        df = pd.read_csv("data/raw/wands/query.csv", sep="\t")
        return df["query"].astype(str).tolist()
    df = pd.read_parquet("data/raw/home_depot/data/train-00000-of-00001-9de242b7603049c1.parquet")
    return df["query"].drop_duplicates().astype(str).tolist()


def vocabulario(queries):
    palavras = set()
    for q in queries:
        palavras.update(q.lower().split())
    return palavras


def analisar():
    linhas = []

    for fonte in FONTES:
        reais = carregar_queries_reais(fonte)
        vocab_real = vocabulario(reais)
        media_palavras_reais = sum(len(q.split()) for q in reais) / len(reais)

        linhas.append({
            "fonte": fonte,
            "condicao": "real",
            "media_palavras": media_palavras_reais,
            "sobreposicao_vocabulario_pct": 100.0,
        })

        for condicao, caminho in ARQUIVOS_SINTETICOS.items():
            df = pd.read_csv(caminho)
            df_fonte = df[df["source"] == fonte]
            sinteticas = df_fonte["query_sintetica"].astype(str).tolist()

            media_palavras = sum(len(q.split()) for q in sinteticas) / len(sinteticas)
            vocab_sintetico = vocabulario(sinteticas)
            sobreposicao = len(vocab_sintetico & vocab_real) / len(vocab_sintetico) * 100

            linhas.append({
                "fonte": fonte,
                "condicao": condicao,
                "media_palavras": media_palavras,
                "sobreposicao_vocabulario_pct": sobreposicao,
            })

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("results/analise_estilo_queries.csv", index=False)
    print(resultado.to_string(index=False))


if __name__ == "__main__":
    analisar()