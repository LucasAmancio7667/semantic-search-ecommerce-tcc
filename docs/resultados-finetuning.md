# Resultados do Fine-Tuning com Dados Sintéticos

## Metodologia

- **Modelos fine-tunados**: `all-MiniLM-L6-v2`, `all-MiniLM-L12-v2`, `all-mpnet-base-v2`, `all-distilroberta-v1`
- **Condições de geração de query sintética**: Claude (LLM) few-shot, Claude one-shot, Qwen (SLM) few-shot, Qwen one-shot
- **Modelos geradores de query sintética**: `claude-haiku-5-5` (LLM), `Qwen2.5-1.5B-Instruct` (SLM)
- **Datasets**: WANDS (42.994 produtos, 480 queries reais) e Home Depot (54.667 produtos, 11.795 queries reais)
- **Técnica**: `SentenceTransformerTrainer` com `MultipleNegativesRankingLoss`, triplas (âncora = query sintética, positivo = produto, negativo = produto aleatório), early stopping por `eval_loss`
- **Métrica**: nDCG, calculado nos cortes K = 5, 10, 15, 25, 50 (tabela completa em `results/ndcg_finetuned_resumo.csv`)
- **Teste de significância**: Wilcoxon signed-rank pareado por query, 32 comparações × 5 cortes de k = 160 testes (`results/wilcoxon_resultados.csv`)

## Resultados — nDCG@10

### WANDS

| Condição | MiniLM6 | MiniLM12 | MPNet | DistilRoBERTa |
|---|---|---|---|---|
| Baseline (sem fine-tuning) | 0.7129 | 0.7552 | 0.7257 | 0.6296 |
| BM25 (lexical) | — | — | — | 0.6800 |
| Claude few-shot | 0.7111 | 0.7200 | 0.7036 | 0.7010 |
| Claude one-shot | 0.7158 | 0.7266 | 0.6976 | 0.6937 |
| Qwen few-shot | 0.7417 | 0.7589 | 0.7426 | 0.7426 |
| **Qwen one-shot** | **0.7731** | **0.7745** | 0.7573 | 0.7324 |

No WANDS, o fine-tuning supera tanto o baseline de embedding quanto o BM25 nas melhores condições.

### Home Depot

| Condição | MiniLM6 | MiniLM12 | MPNet | DistilRoBERTa |
|---|---|---|---|---|
| Baseline (sem fine-tuning) | 0.2977 | 0.3184 | 0.2946 | 0.2751 |
| BM25 (lexical) | — | — | — | 0.3373 |
| Claude few-shot | 0.2963 | 0.3027 | 0.2831 | 0.2681 |
| Claude one-shot | 0.2957 | 0.2979 | 0.2537 | 0.2546 |
| **Qwen few-shot** | **0.3211** | **0.3248** | 0.3000 | 0.2902 |
| Qwen one-shot | 0.3141 | 0.3132 | 0.2918 | 0.2837 |

No Home Depot, o fine-tuning melhora sobre o baseline de embedding sem fine-tuning (ex: MiniLM12: 0.3184 → 0.3248), mas **nenhum combo fine-tunado supera o BM25** (0.3373) nesse dataset — ao contrário do WANDS.

## Teste de Significância (Wilcoxon, p < 0.05)

**LLM vs. SLM (Claude vs. Qwen)**: das 80 comparações pareadas (16 combinações × 5 cortes de k), **todas as 80 deram estatisticamente significativas**, com o Qwen apresentando a média maior em 100% dos casos — em ambos os datasets, nas duas condições de prompt, nos 4 modelos base. Exemplos:

| Dataset | Modelo | k | Comparação | p-valor |
|---|---|---|---|---|
| WANDS | MiniLM12 | 25 | Claude one vs. Qwen one | 2.5e-15 |
| Home Depot | MPNet | 10 | Claude one vs. Qwen one | 8.5e-43 |

**Few-shot vs. One-shot**: resultado misto, dependente do dataset e do modelo base — das 80 comparações, 42 deram significativas.

- WANDS: para o Claude, nenhuma das 20 comparações foi significativa (a estratégia de prompt não afeta o LLM nesse dataset). Para o Qwen, one-shot tende a vencer (13/20 significativas).
- Home Depot: para o Claude, few-shot vence de forma fortemente significativa nos modelos maiores (MPNet, DistilRoBERTa; p na casa de e-32 a e-60). Para o Qwen, few-shot também tende a vencer ligeiramente (16/20 significativas) — padrão oposto ao observado no WANDS.

## Discussão preliminar

1. O fine-tuning com dados sintéticos melhora sobre o baseline de embedding sem fine-tuning nos dois datasets, mas só supera o BM25 lexical no WANDS — no Home Depot, o BM25 continua à frente de todos os combos fine-tunados. Isso sugere que o ganho do fine-tuning depende das características do dataset (relevância categórica vs. contínua, ruído do catálogo).
2. O SLM (Qwen) supera o LLM (Claude) na geração de queries sintéticas de forma consistente e estatisticamente robusta — contrário à expectativa inicial de que o LLM produziria dados de melhor qualidade. Hipótese: o SLM, sendo menos fluente/criativo, gera queries mais curtas e próximas do vocabulário literal do produto, parecidas com buscas reais de clientes.
3. O efeito de few-shot vs. one-shot não é universal — depende do dataset e da capacidade do modelo de embedding, sugerindo que a quantidade de exemplos no prompt interage com características específicas de cada domínio/arquitetura, não substituindo a necessidade de validação empírica por caso.
