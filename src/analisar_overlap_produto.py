import pandas as pd
from src.standardize import standardize_wands, standardize_home_depot

ARQUIVOS_SINTETICOS = {
    "claude_few": "data/synthetic/queries_claude_full.csv",
    "claude_one": "data/synthetic/queries_claude_full_oneshot.csv",
    "qwen_few": "data/synthetic/queries_qwen_full.csv",
    "qwen_one": "data/synthetic/queries_qwen_full_oneshot.csv",
}

FONTES_DOCUMENTOS = {
    "wands": standardize_wands,
    "home_depot": standardize_home_depot,
}


def carregar_queries_reais(fonte):
    if fonte == "wands":
        df = pd.read_csv("data/raw/wands/query.csv", sep="\t")
        return df["query"].astype(str).tolist()
    df = pd.read_parquet("data/raw/home_depot/data/train-00000-of-00001-9de242b7603049c1.parquet")
    return df["query"].drop_duplicates().astype(str).tolist()


def vocabulario(textos):
    palavras = set()
    for t in textos:
        palavras.update(t.lower().split())
    return palavras


def analisar():
    linhas = []

    for fonte, montar_documentos in FONTES_DOCUMENTOS.items():
        documentos = list(montar_documentos())
        textos_produto = [f"{d['title']} {d['description']}" for d in documentos]
        vocab_produto = vocabulario(textos_produto)

        reais = carregar_queries_reais(fonte)
        vocab_reais = vocabulario(reais)
        sobreposicao_real = len(vocab_reais & vocab_produto) / len(vocab_reais) * 100
        linhas.append({
            "fonte": fonte,
            "condicao": "real (referência)",
            "sobreposicao_com_produto_pct": sobreposicao_real,
        })

        for condicao, caminho in ARQUIVOS_SINTETICOS.items():
            df = pd.read_csv(caminho)
            df_fonte = df[df["source"] == fonte]
            sinteticas = df_fonte["query_sintetica"].astype(str).tolist()
            vocab_sintetico = vocabulario(sinteticas)

            sobreposicao = len(vocab_sintetico & vocab_produto) / len(vocab_sintetico) * 100
            linhas.append({
                "fonte": fonte,
                "condicao": condicao,
                "sobreposicao_com_produto_pct": sobreposicao,
            })

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("results/analise_overlap_produto.csv", index=False)
    print(resultado.to_string(index=False))


if __name__ == "__main__":
    analisar()