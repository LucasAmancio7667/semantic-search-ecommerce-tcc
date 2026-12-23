import re
import pandas as pd

CORES = ["teal", "gold", "chrome", "white", "black", "brown", "gray", "grey", "silver", "beige", "tan",
         "cream", "navy", "blue", "red", "green", "yellow", "orange", "purple", "pink", "espresso",
         "chocolate", "walnut", "oak", "mahogany", "cherry", "pine", "maple", "sand", "taupe",
         "charcoal", "bronze", "copper", "brass", "stainless", "ivory", "cognac", "rustic", "floral"]

ARQUIVOS_SINTETICOS = {
    "claude_few": "data/synthetic/queries_claude_full.csv",
    "claude_one": "data/synthetic/queries_claude_full_oneshot.csv",
    "qwen_few": "data/synthetic/queries_qwen_full.csv",
    "qwen_one": "data/synthetic/queries_qwen_full_oneshot.csv",
}


def cores_encontradas(texto):
    texto = str(texto).lower()
    return [c for c in CORES if re.search(r"\b" + c + r"\b", texto)]


def analisar():
    linhas = []
    for condicao, caminho in ARQUIVOS_SINTETICOS.items():
        df = pd.read_csv(caminho)
        if "source" in df.columns:
            df = df[df["source"] == "wands"]
        total = len(df)
        com_cor = 0
        cor_fora_titulo = 0
        for _, row in df.iterrows():
            cores_query = cores_encontradas(row["query_sintetica"])
            if cores_query:
                com_cor += 1
                titulo = str(row["title"]).lower()
                if not any(re.search(r"\b" + c + r"\b", titulo) for c in cores_query):
                    cor_fora_titulo += 1
        linhas.append({
            "condicao": condicao,
            "total_queries": total,
            "pct_com_cor_material": 100 * com_cor / total,
            "pct_cor_fora_titulo": 100 * cor_fora_titulo / total,
        })
        print(f"{condicao}: {total} queries | {com_cor} ({100*com_cor/total:.1f}%) citam cor/material | "
              f"{cor_fora_titulo} ({100*cor_fora_titulo/total:.1f}%) citam cor fora do título")

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("results/analise_atributos_cor.csv", index=False)
    print("\nResultado salvo em results/analise_atributos_cor.csv")


if __name__ == "__main__":
    analisar()
