import pandas as pd
from scipy.stats import wilcoxon

KS = [5, 10, 15, 25, 50]
FONTES = ["wands", "home_depot"]
MODELOS_BASE = ["minilm6", "minilm12", "mpnet", "distilroberta"]

COMPARACOES_GERADOR = [("claude_few", "qwen_few"), ("claude_one", "qwen_one")]
COMPARACOES_PROMPT = [("claude_few", "claude_one"), ("qwen_few", "qwen_one")]


def rodar_testes():
    df = pd.read_csv("results/ndcg_finetuned_por_query.csv")
    linhas = []

    for fonte in FONTES:
        for modelo_base in MODELOS_BASE:
            for k in KS:
                subset = df[(df["fonte"] == fonte) & (df["modelo_base"] == modelo_base) & (df["k"] == k)]
                pivot = subset.pivot(index="query_id", columns="condicao", values="ndcg")

                for tipo, comparacoes in [("llm_vs_slm", COMPARACOES_GERADOR), ("few_vs_one", COMPARACOES_PROMPT)]:
                    for cond_a, cond_b in comparacoes:
                        if cond_a not in pivot.columns or cond_b not in pivot.columns:
                            continue

                        pares = pivot[[cond_a, cond_b]].dropna()
                        if len(pares) < 10:
                            continue

                        estatistica, p_valor = wilcoxon(pares[cond_a], pares[cond_b])

                        linhas.append({
                            "fonte": fonte,
                            "modelo_base": modelo_base,
                            "k": k,
                            "tipo_comparacao": tipo,
                            "condicao_a": cond_a,
                            "condicao_b": cond_b,
                            "media_a": pares[cond_a].mean(),
                            "media_b": pares[cond_b].mean(),
                            "n_queries": len(pares),
                            "estatistica": estatistica,
                            "p_valor": p_valor,
                            "significativo_0.05": p_valor < 0.05,
                        })

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("results/wilcoxon_resultados.csv", index=False)
    print(f"{len(resultado)} testes de Wilcoxon salvos em results/wilcoxon_resultados.csv")

    significativos = resultado[resultado["significativo_0.05"]]
    print(f"{len(significativos)} de {len(resultado)} comparações deram significativas (p<0.05)")


if __name__ == "__main__":
    rodar_testes()