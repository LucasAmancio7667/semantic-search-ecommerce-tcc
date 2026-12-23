import pandas as pd
from scipy.stats import wilcoxon, ttest_rel

KS = [5, 10, 15, 25, 50]
FONTES = ["wands", "home_depot"]
MODELOS_BASE = ["minilm6", "minilm12", "mpnet", "distilroberta"]
CONDICOES_FINETUNED = ["claude_few", "claude_one", "qwen_few", "qwen_one"]


def rodar_testes():
    finetuned = pd.read_csv("results/ndcg_finetuned_por_query.csv")
    baseline = pd.read_csv("results/ndcg_baseline_por_query.csv")

    linhas = []
    for fonte in FONTES:
        for modelo_base in MODELOS_BASE:
            for k in KS:
                ft_subset = finetuned[(finetuned["fonte"] == fonte) & (finetuned["modelo_base"] == modelo_base) & (finetuned["k"] == k)]
                baseline_emb = baseline[(baseline["fonte"] == fonte) & (baseline["condicao"] == modelo_base) & (baseline["k"] == k)].set_index("query_id")["ndcg"]
                bm25 = baseline[(baseline["fonte"] == fonte) & (baseline["condicao"] == "bm25") & (baseline["k"] == k)].set_index("query_id")["ndcg"]

                for condicao_ft in CONDICOES_FINETUNED:
                    ft_scores = ft_subset[ft_subset["condicao"] == condicao_ft].set_index("query_id")["ndcg"]

                    for tipo, comparador in [("finetuned_vs_baseline", baseline_emb), ("finetuned_vs_bm25", bm25)]:
                        pares = pd.DataFrame({"ft": ft_scores, "outro": comparador}).dropna()
                        if len(pares) < 10:
                            continue
                        estat_w, p_w = wilcoxon(pares["ft"], pares["outro"])
                        estat_t, p_t = ttest_rel(pares["ft"], pares["outro"])
                        linhas.append({
                            "fonte": fonte, "modelo_base": modelo_base, "k": k, "tipo_comparacao": tipo,
                            "condicao_finetuned": condicao_ft,
                            "media_finetuned": pares["ft"].mean(), "media_outro": pares["outro"].mean(),
                            "n_queries": len(pares),
                            "estatistica_wilcoxon": estat_w, "p_valor_wilcoxon": p_w, "significativo_wilcoxon_0.05": p_w < 0.05,
                            "estatistica_t": estat_t, "p_valor_t": p_t, "significativo_t_0.05": p_t < 0.05,
                        })

    resultado = pd.DataFrame(linhas)
    resultado.to_csv("results/significancia_vs_baseline.csv", index=False)
    print(f"{len(resultado)} comparações salvas em results/significancia_vs_baseline.csv")

    for tipo in resultado["tipo_comparacao"].unique():
        subset = resultado[resultado["tipo_comparacao"] == tipo]
        sig_w = subset["significativo_wilcoxon_0.05"].sum()
        sig_t = subset["significativo_t_0.05"].sum()
        venceu_ft = (subset["media_finetuned"] > subset["media_outro"]).sum()
        print(f"{tipo}: {len(subset)} testes | Wilcoxon sig={sig_w} | teste t sig={sig_t} | fine-tunado venceu em média {venceu_ft}/{len(subset)}")


if __name__ == "__main__":
    rodar_testes()
