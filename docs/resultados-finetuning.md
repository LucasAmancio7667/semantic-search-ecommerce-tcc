# Resultados do Fine-Tuning com Dados Sintéticos

## Metodologia

- **Modelos fine-tunados**: `all-MiniLM-L6-v2`, `all-MiniLM-L12-v2`, `all-mpnet-base-v2`, `all-distilroberta-v1`
- **Condições de geração de query sintética**: Claude (LLM) few-shot, Claude one-shot, Qwen (SLM) few-shot, Qwen one-shot
- **Modelos geradores de query sintética**: `claude-haiku-5-5` (LLM), `Qwen2.5-1.5B-Instruct` (SLM)
- **Datasets**: WANDS (42.994 produtos, 480 queries reais) e Home Depot (54.667 produtos, 11.795 queries reais)
- **Técnica**: `SentenceTransformerTrainer` com `MultipleNegativesRankingLoss`, triplas (âncora = query sintética, positivo = produto, negativo = produto aleatório), early stopping por `eval_loss`
- **Métrica**: nDCG, calculado nos cortes K = 5, 10, 15, 25, 50 (tabela completa em `results/ndcg_finetuned_resumo.csv`)
- **Testes de significância**: Wilcoxon signed-rank e teste t pareado, ambos por query, comparando (a) as 4 condições fine-tunadas entre si (`results/wilcoxon_resultados.csv`, `results/teste_t_resultados.csv`) e (b) cada condição fine-tunada contra o baseline sem fine-tuning e contra o BM25 (`results/significancia_vs_baseline.csv`)

## Resultados completos — WANDS

| Combinação | nDCG@5 | nDCG@10 | nDCG@15 | nDCG@25 | nDCG@50 |
|---|---|---|---|---|---|
| wands_bm25 | 0.6835 | 0.6800 | 0.6908 | 0.7187 | 0.8361 |
| wands_baseline_minilm6 | 0.7097 | 0.7129 | 0.7153 | 0.7366 | 0.8447 |
| wands_baseline_minilm12 | 0.7536 | 0.7552 | 0.7582 | 0.7765 | 0.8701 |
| wands_baseline_mpnet | 0.7243 | 0.7257 | 0.7273 | 0.7479 | 0.8531 |
| wands_baseline_distilroberta | 0.6312 | 0.6296 | 0.6413 | 0.6684 | 0.7871 |
| wands_oneshot_qwen_minilm6 | 0.7653 | 0.7731 | 0.7806 | 0.7952 | 0.8743 |
| wands_oneshot_qwen_minilm12 | 0.7682 | 0.7745 | 0.7833 | 0.7991 | 0.8725 |
| wands_oneshot_qwen_mpnet | 0.7494 | 0.7573 | 0.7657 | 0.7834 | 0.8615 |
| wands_oneshot_qwen_distilroberta | 0.7261 | 0.7324 | 0.7388 | 0.7588 | 0.8461 |
| wands_fewshot_qwen_minilm6 | 0.7387 | 0.7417 | 0.7448 | 0.7630 | 0.8549 |
| wands_fewshot_qwen_minilm12 | 0.7552 | 0.7589 | 0.7625 | 0.7804 | 0.8626 |
| wands_fewshot_qwen_mpnet | 0.7332 | 0.7426 | 0.7457 | 0.7653 | 0.8511 |
| wands_fewshot_qwen_distilroberta | 0.7344 | 0.7426 | 0.7480 | 0.7666 | 0.8512 |
| wands_oneshot_claude_minilm6 | 0.7114 | 0.7158 | 0.7226 | 0.7408 | 0.8403 |
| wands_oneshot_claude_minilm12 | 0.7201 | 0.7266 | 0.7306 | 0.7472 | 0.8485 |
| wands_oneshot_claude_mpnet | 0.6894 | 0.6976 | 0.7088 | 0.7305 | 0.8317 |
| wands_oneshot_claude_distilroberta | 0.6885 | 0.6937 | 0.7029 | 0.7196 | 0.8276 |
| wands_fewshot_claude_minilm6 | 0.7047 | 0.7111 | 0.7168 | 0.7376 | 0.8388 |
| wands_fewshot_claude_minilm12 | 0.7144 | 0.7200 | 0.7263 | 0.7447 | 0.8418 |
| wands_fewshot_claude_mpnet | 0.6962 | 0.7036 | 0.7106 | 0.7319 | 0.8340 |
| wands_fewshot_claude_distilroberta | 0.6950 | 0.7010 | 0.7059 | 0.7270 | 0.8302 |

No WANDS, o fine-tuning supera tanto o baseline de embedding quanto o BM25 nas melhores condições (destaque para `wands_oneshot_qwen_minilm12`, nDCG@10 = 0.7745).

## Resultados completos — Home Depot

| Combinação | nDCG@5 | nDCG@10 | nDCG@15 | nDCG@25 | nDCG@50 |
|---|---|---|---|---|---|
| home_depot_bm25 | 0.2900 | 0.3373 | 0.3720 | 0.4121 | 0.4610 |
| home_depot_baseline_minilm6 | 0.2548 | 0.2977 | 0.3293 | 0.3678 | 0.4148 |
| home_depot_baseline_minilm12 | 0.2741 | 0.3184 | 0.3511 | 0.3898 | 0.4370 |
| home_depot_baseline_mpnet | 0.2523 | 0.2946 | 0.3268 | 0.3658 | 0.4124 |
| home_depot_baseline_distilroberta | 0.2343 | 0.2751 | 0.3046 | 0.3395 | 0.3852 |
| home_depot_fewshot_qwen_minilm6 | 0.2791 | 0.3211 | 0.3535 | 0.3911 | 0.4390 |
| home_depot_fewshot_qwen_minilm12 | 0.2825 | 0.3248 | 0.3553 | 0.3927 | 0.4394 |
| home_depot_fewshot_qwen_mpnet | 0.2590 | 0.3000 | 0.3307 | 0.3662 | 0.4126 |
| home_depot_fewshot_qwen_distilroberta | 0.2506 | 0.2902 | 0.3198 | 0.3558 | 0.4013 |
| home_depot_oneshot_qwen_minilm6 | 0.2738 | 0.3141 | 0.3462 | 0.3839 | 0.4328 |
| home_depot_oneshot_qwen_minilm12 | 0.2732 | 0.3132 | 0.3440 | 0.3819 | 0.4287 |
| home_depot_oneshot_qwen_mpnet | 0.2533 | 0.2918 | 0.3210 | 0.3561 | 0.4023 |
| home_depot_oneshot_qwen_distilroberta | 0.2453 | 0.2837 | 0.3127 | 0.3487 | 0.3958 |
| home_depot_fewshot_claude_minilm6 | 0.2531 | 0.2963 | 0.3285 | 0.3686 | 0.4177 |
| home_depot_fewshot_claude_minilm12 | 0.2592 | 0.3027 | 0.3356 | 0.3749 | 0.4238 |
| home_depot_fewshot_claude_mpnet | 0.2424 | 0.2831 | 0.3141 | 0.3525 | 0.4029 |
| home_depot_fewshot_claude_distilroberta | 0.2288 | 0.2681 | 0.2995 | 0.3370 | 0.3864 |
| home_depot_oneshot_claude_minilm6 | 0.2516 | 0.2957 | 0.3285 | 0.3681 | 0.4180 |
| home_depot_oneshot_claude_minilm12 | 0.2562 | 0.2979 | 0.3315 | 0.3720 | 0.4204 |
| home_depot_oneshot_claude_mpnet | 0.2140 | 0.2537 | 0.2841 | 0.3218 | 0.3705 |
| home_depot_oneshot_claude_distilroberta | 0.2150 | 0.2546 | 0.2860 | 0.3235 | 0.3731 |

No Home Depot, o fine-tuning melhora sobre o baseline de embedding sem fine-tuning em boa parte dos casos (ex: `home_depot_fewshot_qwen_minilm12`, nDCG@10: 0.3184 → 0.3248), mas **nenhum combo fine-tunado supera o BM25** (0.3373 em @10) nesse dataset — ao contrário do WANDS. A seção seguinte mostra que essa impressão descritiva se confirma estatisticamente, com uma nuance importante sobre quando o fine-tuning de fato ajuda.

## Teste de Significância — Condições Fine-tunadas Entre Si (Wilcoxon, p < 0.05)

**LLM vs. SLM (Claude vs. Qwen)**: das 80 comparações pareadas (16 combinações × 5 cortes de k), **todas as 80 deram estatisticamente significativas**, com o Qwen apresentando a média maior em 100% dos casos — em ambos os datasets, nas duas condições de prompt, nos 4 modelos base. Exemplos:

| Dataset | Modelo | k | Comparação | p-valor |
|---|---|---|---|---|
| WANDS | MiniLM12 | 25 | Claude one vs. Qwen one | 2.5e-15 |
| Home Depot | MPNet | 10 | Claude one vs. Qwen one | 8.5e-43 |

**Few-shot vs. One-shot**: resultado misto, dependente do dataset e do modelo base — das 80 comparações, 42 deram significativas.

- WANDS: para o Claude, nenhuma das 20 comparações foi significativa (a estratégia de prompt não afeta o LLM nesse dataset). Para o Qwen, one-shot tende a vencer (13/20 significativas).
- Home Depot: para o Claude, few-shot vence de forma fortemente significativa nos modelos maiores (MPNet, DistilRoBERTa; p na casa de e-32 a e-60). Para o Qwen, few-shot também tende a vencer ligeiramente (16/20 significativas) — padrão oposto ao observado no WANDS.

## Validação Cruzada: Teste t Pareado vs. Wilcoxon

Como verificação de robustez metodológica, repetimos as 160 comparações acima usando um teste t pareado, além do Wilcoxon.

**Premissas verificadas antes de rodar o teste t**: o teste t pareado assume que a *diferença* de nDCG entre as duas condições (não o nDCG bruto de cada uma) segue uma distribuição aproximadamente normal. Analisando os histogramas das diferenças por query (k=10, modelo MiniLM12), a assimetria (skew) ficou sempre entre -0,72 e 0,18 — moderada, não extrema. A proporção de diferenças além de 3 desvios-padrão da média ficou em torno de 2% (WANDS) e 2% (Home Depot), acima do ~0,27% esperado numa normal perfeita, indicando caudas um pouco mais pesadas que o normal. Dado o tamanho amostral (n=480 no WANDS, n≈11.795 no Home Depot), o Teorema Central do Limite garante que a distribuição da *média* das diferenças se aproxima de uma normal mesmo com essa leve fuga da normalidade nos dados brutos — validando o uso do teste t aqui.

**Resultado da comparação**: o teste t deu **122 de 160** comparações significativas (p<0,05), contra **121 de 160** no Wilcoxon. Os dois testes concordam (mesma conclusão significativo/não-significativo) em **151 das 160 comparações (94,4%)**. As 9 discordâncias estão todas concentradas nas comparações `qwen_few vs. qwen_one` — exatamente a comparação onde o efeito é mais marginal (nem grande o suficiente para ser óbvio, nem pequeno o suficiente para ser claramente nulo), tornando o resultado sensível a qual teste é usado. Nenhuma discordância ocorre nas comparações LLM vs. SLM, que são as mais fortes e centrais do trabalho — reforçando que esse é o achado mais robusto do TCC, independente da escolha de teste estatístico.

### Tabela completa — Wilcoxon vs. Teste t (160 comparações)

| Fonte | Comparação | Modelo | k | p-valor Wilcoxon | p-valor teste t | Concordam? |
|---|---|---|---|---|---|---|
| home_depot | claude_few vs claude_one | distilroberta | 5 | 7.21e-11 | 5.69e-11 | Sim |
| home_depot | claude_few vs claude_one | distilroberta | 10 | 2.01e-11 | 2.70e-11 | Sim |
| home_depot | claude_few vs claude_one | distilroberta | 15 | 2.52e-11 | 1.45e-11 | Sim |
| home_depot | claude_few vs claude_one | distilroberta | 25 | 3.50e-12 | 1.56e-12 | Sim |
| home_depot | claude_few vs claude_one | distilroberta | 50 | 9.90e-16 | 1.00e-14 | Sim |
| home_depot | claude_few vs claude_one | minilm12 | 5 | 0.1320 | 0.1587 | Sim |
| home_depot | claude_few vs claude_one | minilm12 | 10 | 0.0102 | 0.0161 | Sim |
| home_depot | claude_few vs claude_one | minilm12 | 15 | 0.0164 | 0.0318 | Sim |
| home_depot | claude_few vs claude_one | minilm12 | 25 | 0.1160 | 0.1156 | Sim |
| home_depot | claude_few vs claude_one | minilm12 | 50 | 0.0151 | 0.0390 | Sim |
| home_depot | claude_few vs claude_one | minilm6 | 5 | 0.3282 | 0.4614 | Sim |
| home_depot | claude_few vs claude_one | minilm6 | 10 | 0.7670 | 0.7421 | Sim |
| home_depot | claude_few vs claude_one | minilm6 | 15 | 0.8741 | 0.9690 | Sim |
| home_depot | claude_few vs claude_one | minilm6 | 25 | 0.9079 | 0.7924 | Sim |
| home_depot | claude_few vs claude_one | minilm6 | 50 | 0.6104 | 0.8591 | Sim |
| home_depot | claude_few vs claude_one | mpnet | 5 | 2.25e-32 | 1.95e-33 | Sim |
| home_depot | claude_few vs claude_one | mpnet | 10 | 1.33e-37 | 2.78e-38 | Sim |
| home_depot | claude_few vs claude_one | mpnet | 15 | 3.74e-39 | 5.58e-41 | Sim |
| home_depot | claude_few vs claude_one | mpnet | 25 | 6.86e-44 | 7.48e-46 | Sim |
| home_depot | claude_few vs claude_one | mpnet | 50 | 2.13e-60 | 8.58e-61 | Sim |
| home_depot | qwen_few vs qwen_one | distilroberta | 5 | 0.0507 | 0.0404 | **Não** |
| home_depot | qwen_few vs qwen_one | distilroberta | 10 | 0.0298 | 0.0107 | Sim |
| home_depot | qwen_few vs qwen_one | distilroberta | 15 | 0.0230 | 0.0054 | Sim |
| home_depot | qwen_few vs qwen_one | distilroberta | 25 | 0.0188 | 0.0041 | Sim |
| home_depot | qwen_few vs qwen_one | distilroberta | 50 | 0.0717 | 0.0151 | **Não** |
| home_depot | qwen_few vs qwen_one | minilm12 | 5 | 0.0038 | 0.0005 | Sim |
| home_depot | qwen_few vs qwen_one | minilm12 | 10 | 0.0003 | 8.63e-06 | Sim |
| home_depot | qwen_few vs qwen_one | minilm12 | 15 | 0.0003 | 8.82e-06 | Sim |
| home_depot | qwen_few vs qwen_one | minilm12 | 25 | 0.0004 | 1.23e-05 | Sim |
| home_depot | qwen_few vs qwen_one | minilm12 | 50 | 0.0004 | 2.35e-06 | Sim |
| home_depot | qwen_few vs qwen_one | minilm6 | 5 | 0.1484 | 0.0389 | **Não** |
| home_depot | qwen_few vs qwen_one | minilm6 | 10 | 0.0264 | 0.0047 | Sim |
| home_depot | qwen_few vs qwen_one | minilm6 | 15 | 0.0345 | 0.0028 | Sim |
| home_depot | qwen_few vs qwen_one | minilm6 | 25 | 0.0483 | 0.0020 | Sim |
| home_depot | qwen_few vs qwen_one | minilm6 | 50 | 0.1496 | 0.0043 | **Não** |
| home_depot | qwen_few vs qwen_one | mpnet | 5 | 0.0686 | 0.0308 | **Não** |
| home_depot | qwen_few vs qwen_one | mpnet | 10 | 0.0086 | 0.0014 | Sim |
| home_depot | qwen_few vs qwen_one | mpnet | 15 | 0.0007 | 0.0001 | Sim |
| home_depot | qwen_few vs qwen_one | mpnet | 25 | 0.0005 | 4.50e-05 | Sim |
| home_depot | qwen_few vs qwen_one | mpnet | 50 | 0.0003 | 6.81e-06 | Sim |
| home_depot | claude_few vs qwen_few | distilroberta | 5 | 1.25e-13 | 4.06e-14 | Sim |
| home_depot | claude_few vs qwen_few | distilroberta | 10 | 9.25e-14 | 5.87e-15 | Sim |
| home_depot | claude_few vs qwen_few | distilroberta | 15 | 2.80e-11 | 5.04e-13 | Sim |
| home_depot | claude_few vs qwen_few | distilroberta | 25 | 2.71e-10 | 7.73e-12 | Sim |
| home_depot | claude_few vs qwen_few | distilroberta | 50 | 1.92e-06 | 4.82e-09 | Sim |
| home_depot | claude_few vs qwen_few | minilm12 | 5 | 4.35e-14 | 4.99e-16 | Sim |
| home_depot | claude_few vs qwen_few | minilm12 | 10 | 3.94e-13 | 2.40e-15 | Sim |
| home_depot | claude_few vs qwen_few | minilm12 | 15 | 2.98e-10 | 9.35e-13 | Sim |
| home_depot | claude_few vs qwen_few | minilm12 | 25 | 1.06e-08 | 3.90e-11 | Sim |
| home_depot | claude_few vs qwen_few | minilm12 | 50 | 1.18e-06 | 5.56e-10 | Sim |
| home_depot | claude_few vs qwen_few | minilm6 | 5 | 6.12e-18 | 7.85e-21 | Sim |
| home_depot | claude_few vs qwen_few | minilm6 | 10 | 4.50e-16 | 6.62e-20 | Sim |
| home_depot | claude_few vs qwen_few | minilm6 | 15 | 1.75e-16 | 1.23e-20 | Sim |
| home_depot | claude_few vs qwen_few | minilm6 | 25 | 2.49e-13 | 4.81e-18 | Sim |
| home_depot | claude_few vs qwen_few | minilm6 | 50 | 2.09e-12 | 9.95e-19 | Sim |
| home_depot | claude_few vs qwen_few | mpnet | 5 | 7.98e-09 | 4.35e-09 | Sim |
| home_depot | claude_few vs qwen_few | mpnet | 10 | 2.44e-09 | 4.53e-10 | Sim |
| home_depot | claude_few vs qwen_few | mpnet | 15 | 1.60e-08 | 7.14e-10 | Sim |
| home_depot | claude_few vs qwen_few | mpnet | 25 | 4.94e-06 | 1.49e-07 | Sim |
| home_depot | claude_few vs qwen_few | mpnet | 50 | 0.0023 | 6.20e-05 | Sim |
| home_depot | claude_one vs qwen_one | distilroberta | 5 | 3.97e-28 | 8.57e-29 | Sim |
| home_depot | claude_one vs qwen_one | distilroberta | 10 | 2.33e-27 | 8.77e-28 | Sim |
| home_depot | claude_one vs qwen_one | distilroberta | 15 | 1.74e-23 | 2.53e-24 | Sim |
| home_depot | claude_one vs qwen_one | distilroberta | 25 | 3.88e-22 | 3.07e-23 | Sim |
| home_depot | claude_one vs qwen_one | distilroberta | 50 | 1.21e-20 | 4.20e-22 | Sim |
| home_depot | claude_one vs qwen_one | minilm12 | 5 | 5.36e-10 | 2.61e-10 | Sim |
| home_depot | claude_one vs qwen_one | minilm12 | 10 | 3.99e-09 | 4.04e-09 | Sim |
| home_depot | claude_one vs qwen_one | minilm12 | 15 | 2.33e-06 | 1.05e-06 | Sim |
| home_depot | claude_one vs qwen_one | minilm12 | 25 | 9.28e-05 | 5.91e-05 | Sim |
| home_depot | claude_one vs qwen_one | minilm12 | 50 | 0.0004 | 0.0003 | Sim |
| home_depot | claude_one vs qwen_one | minilm6 | 5 | 2.15e-18 | 7.08e-18 | Sim |
| home_depot | claude_one vs qwen_one | minilm6 | 10 | 5.09e-14 | 1.42e-13 | Sim |
| home_depot | claude_one vs qwen_one | minilm6 | 15 | 2.26e-12 | 6.69e-13 | Sim |
| home_depot | claude_one vs qwen_one | minilm6 | 25 | 3.64e-10 | 3.55e-11 | Sim |
| home_depot | claude_one vs qwen_one | minilm6 | 50 | 1.86e-10 | 9.55e-12 | Sim |
| home_depot | claude_one vs qwen_one | mpnet | 5 | 1.13e-43 | 2.50e-43 | Sim |
| home_depot | claude_one vs qwen_one | mpnet | 10 | 8.54e-43 | 9.04e-43 | Sim |
| home_depot | claude_one vs qwen_one | mpnet | 15 | 4.47e-40 | 4.46e-41 | Sim |
| home_depot | claude_one vs qwen_one | mpnet | 25 | 1.18e-35 | 8.92e-38 | Sim |
| home_depot | claude_one vs qwen_one | mpnet | 50 | 2.95e-36 | 9.93e-38 | Sim |
| wands | claude_few vs claude_one | distilroberta | 5 | 0.5027 | 0.4274 | Sim |
| wands | claude_few vs claude_one | distilroberta | 10 | 0.4162 | 0.2980 | Sim |
| wands | claude_few vs claude_one | distilroberta | 15 | 0.6502 | 0.6459 | Sim |
| wands | claude_few vs claude_one | distilroberta | 25 | 0.1949 | 0.1996 | Sim |
| wands | claude_few vs claude_one | distilroberta | 50 | 0.2539 | 0.5322 | Sim |
| wands | claude_few vs claude_one | minilm12 | 5 | 0.6834 | 0.5235 | Sim |
| wands | claude_few vs claude_one | minilm12 | 10 | 0.8233 | 0.3694 | Sim |
| wands | claude_few vs claude_one | minilm12 | 15 | 0.9529 | 0.5275 | Sim |
| wands | claude_few vs claude_one | minilm12 | 25 | 0.7785 | 0.6841 | Sim |
| wands | claude_few vs claude_one | minilm12 | 50 | 0.8974 | 0.1675 | Sim |
| wands | claude_few vs claude_one | minilm6 | 5 | 0.3940 | 0.3643 | Sim |
| wands | claude_few vs claude_one | minilm6 | 10 | 0.5382 | 0.4599 | Sim |
| wands | claude_few vs claude_one | minilm6 | 15 | 0.5639 | 0.3067 | Sim |
| wands | claude_few vs claude_one | minilm6 | 25 | 0.7880 | 0.5039 | Sim |
| wands | claude_few vs claude_one | minilm6 | 50 | 0.9700 | 0.6864 | Sim |
| wands | claude_few vs claude_one | mpnet | 5 | 0.4976 | 0.4786 | Sim |
| wands | claude_few vs claude_one | mpnet | 10 | 0.4415 | 0.4496 | Sim |
| wands | claude_few vs claude_one | mpnet | 15 | 0.9910 | 0.8008 | Sim |
| wands | claude_few vs claude_one | mpnet | 25 | 0.8375 | 0.8397 | Sim |
| wands | claude_few vs claude_one | mpnet | 50 | 0.4913 | 0.6478 | Sim |
| wands | qwen_few vs qwen_one | distilroberta | 5 | 0.3562 | 0.5024 | Sim |
| wands | qwen_few vs qwen_one | distilroberta | 10 | 0.1444 | 0.3469 | Sim |
| wands | qwen_few vs qwen_one | distilroberta | 15 | 0.1286 | 0.3671 | Sim |
| wands | qwen_few vs qwen_one | distilroberta | 25 | 0.1873 | 0.3930 | Sim |
| wands | qwen_few vs qwen_one | distilroberta | 50 | 0.0456 | 0.4788 | **Não** |
| wands | qwen_few vs qwen_one | minilm12 | 5 | 0.1762 | 0.2258 | Sim |
| wands | qwen_few vs qwen_one | minilm12 | 10 | 0.0322 | 0.0869 | **Não** |
| wands | qwen_few vs qwen_one | minilm12 | 15 | 0.0011 | 0.0138 | Sim |
| wands | qwen_few vs qwen_one | minilm12 | 25 | 0.0001 | 0.0125 | Sim |
| wands | qwen_few vs qwen_one | minilm12 | 50 | 0.0010 | 0.1237 | **Não** |
| wands | qwen_few vs qwen_one | minilm6 | 5 | 0.0014 | 0.0064 | Sim |
| wands | qwen_few vs qwen_one | minilm6 | 10 | 6.92e-05 | 0.0002 | Sim |
| wands | qwen_few vs qwen_one | minilm6 | 15 | 1.46e-06 | 5.29e-06 | Sim |
| wands | qwen_few vs qwen_one | minilm6 | 25 | 1.78e-07 | 5.98e-06 | Sim |
| wands | qwen_few vs qwen_one | minilm6 | 50 | 3.04e-06 | 0.0011 | Sim |
| wands | qwen_few vs qwen_one | mpnet | 5 | 0.0830 | 0.1615 | Sim |
| wands | qwen_few vs qwen_one | mpnet | 10 | 0.0734 | 0.1531 | Sim |
| wands | qwen_few vs qwen_one | mpnet | 15 | 0.0157 | 0.0425 | Sim |
| wands | qwen_few vs qwen_one | mpnet | 25 | 0.0030 | 0.0478 | Sim |
| wands | qwen_few vs qwen_one | mpnet | 50 | 0.0063 | 0.1776 | **Não** |
| wands | claude_few vs qwen_few | distilroberta | 5 | 0.0004 | 0.0022 | Sim |
| wands | claude_few vs qwen_few | distilroberta | 10 | 6.04e-05 | 0.0005 | Sim |
| wands | claude_few vs qwen_few | distilroberta | 15 | 1.63e-05 | 0.0003 | Sim |
| wands | claude_few vs qwen_few | distilroberta | 25 | 4.89e-06 | 0.0002 | Sim |
| wands | claude_few vs qwen_few | distilroberta | 50 | 4.20e-05 | 0.0095 | Sim |
| wands | claude_few vs qwen_few | minilm12 | 5 | 9.51e-05 | 0.0004 | Sim |
| wands | claude_few vs qwen_few | minilm12 | 10 | 1.92e-05 | 0.0001 | Sim |
| wands | claude_few vs qwen_few | minilm12 | 15 | 2.17e-05 | 0.0002 | Sim |
| wands | claude_few vs qwen_few | minilm12 | 25 | 1.51e-06 | 3.25e-05 | Sim |
| wands | claude_few vs qwen_few | minilm12 | 50 | 2.96e-06 | 0.0062 | Sim |
| wands | claude_few vs qwen_few | minilm6 | 5 | 0.0058 | 0.0024 | Sim |
| wands | claude_few vs qwen_few | minilm6 | 10 | 0.0033 | 0.0022 | Sim |
| wands | claude_few vs qwen_few | minilm6 | 15 | 0.0111 | 0.0028 | Sim |
| wands | claude_few vs qwen_few | minilm6 | 25 | 0.0080 | 0.0027 | Sim |
| wands | claude_few vs qwen_few | minilm6 | 50 | 0.0246 | 0.0243 | Sim |
| wands | claude_few vs qwen_few | mpnet | 5 | 0.0101 | 0.0074 | Sim |
| wands | claude_few vs qwen_few | mpnet | 10 | 0.0020 | 0.0012 | Sim |
| wands | claude_few vs qwen_few | mpnet | 15 | 0.0034 | 0.0016 | Sim |
| wands | claude_few vs qwen_few | mpnet | 25 | 0.0029 | 0.0009 | Sim |
| wands | claude_few vs qwen_few | mpnet | 50 | 0.0221 | 0.0409 | Sim |
| wands | claude_one vs qwen_one | distilroberta | 5 | 0.0014 | 0.0023 | Sim |
| wands | claude_one vs qwen_one | distilroberta | 10 | 0.0002 | 0.0004 | Sim |
| wands | claude_one vs qwen_one | distilroberta | 15 | 7.82e-05 | 0.0005 | Sim |
| wands | claude_one vs qwen_one | distilroberta | 25 | 1.72e-07 | 2.05e-05 | Sim |
| wands | claude_one vs qwen_one | distilroberta | 50 | 1.31e-05 | 0.0101 | Sim |
| wands | claude_one vs qwen_one | minilm12 | 5 | 1.31e-06 | 1.33e-05 | Sim |
| wands | claude_one vs qwen_one | minilm12 | 10 | 6.41e-09 | 5.08e-07 | Sim |
| wands | claude_one vs qwen_one | minilm12 | 15 | 2.40e-12 | 1.88e-09 | Sim |
| wands | claude_one vs qwen_one | minilm12 | 25 | 2.53e-15 | 4.21e-11 | Sim |
| wands | claude_one vs qwen_one | minilm12 | 50 | 1.35e-11 | 7.29e-05 | Sim |
| wands | claude_one vs qwen_one | minilm6 | 5 | 2.04e-06 | 1.76e-06 | Sim |
| wands | claude_one vs qwen_one | minilm6 | 10 | 1.98e-09 | 1.35e-08 | Sim |
| wands | claude_one vs qwen_one | minilm6 | 15 | 1.02e-10 | 8.86e-10 | Sim |
| wands | claude_one vs qwen_one | minilm6 | 25 | 1.72e-12 | 1.64e-10 | Sim |
| wands | claude_one vs qwen_one | minilm6 | 50 | 1.53e-11 | 7.27e-07 | Sim |
| wands | claude_one vs qwen_one | mpnet | 5 | 2.72e-06 | 3.81e-06 | Sim |
| wands | claude_one vs qwen_one | mpnet | 10 | 3.38e-09 | 5.06e-08 | Sim |
| wands | claude_one vs qwen_one | mpnet | 15 | 2.97e-10 | 1.89e-08 | Sim |
| wands | claude_one vs qwen_one | mpnet | 25 | 5.33e-12 | 3.05e-09 | Sim |
| wands | claude_one vs qwen_one | mpnet | 50 | 8.03e-09 | 3.22e-05 | Sim |

## Teste de Significância — Fine-tunado vs. Baseline e BM25

Além de comparar as condições fine-tunadas entre si, testamos (Wilcoxon e teste t, 320 comparações no total) se o fine-tuning de fato melhora sobre (a) o embedding baseline sem fine-tuning e (b) o BM25.

**Fine-tunado vs. BM25**: resultado categórico. No Home Depot, o fine-tunado perde para o BM25 em **80 de 80** comparações (0% de vitórias) — nenhuma condição ou modelo supera o BM25 nesse dataset, confirmando estatisticamente o que a tabela de médias já sugeria. No WANDS, o fine-tunado vence em **77 de 80** comparações — as 3 exceções ocorrem todas em k=50, onde o BM25 tem um salto de desempenho.

**Fine-tunado vs. baseline embedding (sem fine-tuning)**: aqui aparece um resultado mais nuançado e importante. Das 114 comparações que deram significativas (de 160 totais), **80 são vitórias do fine-tuning e 34 são derrotas** — ou seja, fazer fine-tuning com dados sintéticos *nem sempre* melhora o modelo; em uma fração relevante dos casos, ele piora em relação a simplesmente usar o embedding pré-treinado sem nenhum ajuste. A quebra por condição geradora revela o padrão:

| Dataset | Condição | Derrotas significativas | Vitórias significativas |
|---|---|---|---|
| Home Depot | claude_few | 8 | 6 |
| Home Depot | claude_one | 15 | 5 |
| Home Depot | qwen_few | 0 | 15 |
| Home Depot | qwen_one | 0 | 10 |
| WANDS | claude_few | 5 | 5 |
| WANDS | claude_one | 5 | 5 |
| WANDS | qwen_few | 1 | 14 |
| WANDS | qwen_one | 0 | 20 |

O Qwen **nunca** perde de forma significativa contra o baseline (0 derrotas em ambos os datasets) — fine-tunar com dados do Qwen é consistentemente seguro ou benéfico. Já o Claude, especialmente na condição one-shot no Home Depot, perde de forma significativa na maioria das comparações (15 derrotas contra 5 vitórias) — fine-tunar com dados sintéticos do Claude pode efetivamente *piorar* o modelo em relação a não fazer fine-tuning nenhum.

## Discussão preliminar

1. O fine-tuning com dados sintéticos **não melhora universalmente** sobre o baseline de embedding sem fine-tuning — o resultado depende fortemente de qual gerador produziu os dados de treino. Com Qwen, o fine-tuning é consistentemente seguro ou benéfico; com Claude, pode piorar o modelo, principalmente no Home Depot. Em nenhum dos dois datasets o fine-tuning supera o BM25 no Home Depot, mas no WANDS ele supera o BM25 na grande maioria dos cortes.
2. O SLM (Qwen) supera o LLM (Claude) na geração de queries sintéticas de forma consistente e estatisticamente robusta — contrário à expectativa inicial de que o LLM produziria dados de melhor qualidade. Esse efeito é robusto à escolha de teste estatístico (Wilcoxon ou teste t concordam em 100% dos casos LLM vs. SLM).
3. O efeito de few-shot vs. one-shot não é universal — depende do dataset e da capacidade do modelo de embedding, e estatisticamente fica numa "zona cinzenta" (os dois testes discordam em 9 de 80 comparações nessa categoria), ao contrário do efeito LLM vs. SLM, que nunca gera discordância entre os testes.

## Análise de Estilo das Queries Sintéticas

Para investigar por que o Qwen (SLM) supera o Claude (LLM) de forma tão consistente, comparamos as queries sintéticas de cada gerador em quatro dimensões: comprimento, sobreposição de vocabulário com as queries reais, sobreposição de vocabulário com o catálogo de produtos, e presença de atributos específicos (cor/material) não mencionados no título do produto.

### Comprimento médio (nº de palavras)

| Fonte | Real | Claude few | Claude one | Qwen few | Qwen one |
|---|---|---|---|---|---|
| WANDS | 3.38 | 4.78 | 5.75 | 2.57 | 3.90 |
| Home Depot | 3.26 | 4.43 | 5.37 | 2.53 | 4.36 |

O Qwen produz queries consistentemente mais curtas e mais próximas do comprimento médio das queries reais, nos dois datasets.

### Sobreposição de vocabulário com queries reais (%)

| Fonte | Claude few | Claude one | Qwen few | Qwen one |
|---|---|---|---|---|
| WANDS | 14.31 | 12.05 | 11.09 | 9.10 |
| Home Depot | 49.80 | 44.19 | 46.74 | 36.81 |

Contrário ao esperado: o Claude tem sobreposição de vocabulário com as queries reais **maior** que o Qwen em todos os casos (possivelmente um efeito do maior comprimento das queries do Claude, que naturalmente aumenta a chance de sobreposição).

### Sobreposição de vocabulário com o catálogo de produtos (%)

| Fonte | Real (referência) | Claude few | Claude one | Qwen few | Qwen one |
|---|---|---|---|---|---|
| WANDS | 94.60 | 96.77 | 89.07 | 95.53 | 89.08 |
| Home Depot | 67.72 | 95.69 | 91.33 | 94.68 | 91.10 |

Aqui, Claude e Qwen ficam praticamente equivalentes — o que varia de forma consistente é a condição de prompt (few-shot sempre tem sobreposição maior que one-shot, independentemente do gerador), não o tamanho do modelo. Note-se também a diferença estrutural entre datasets: as queries reais do WANDS têm 94,60% de sobreposição com o catálogo, contra apenas 67,72% no Home Depot — ou seja, clientes reais do Home Depot usam vocabulário bem mais distante do texto do produto do que no WANDS. Testamos se essa diferença explicaria a nota geral mais baixa de todos os modelos no Home Depot, mas a razão de desempenho Home Depot/WANDS é proporcionalmente **menor** nos modelos de embedding (40,6%–43,7%) do que no BM25 (49,6%) — o oposto do esperado se a causa fosse puramente a sobreposição de vocabulário, já que o BM25 (puramente lexical) deveria ser o mais sensível a esse fator. Isso indica que a nota geral mais baixa no Home Depot tem outra causa dominante (possivelmente a escala de relevância contínua do dataset, ou características do catálogo), não a sobreposição de vocabulário em si.

### Presença de atributos específicos (cor/material) não mencionados no título do produto (%)

Esta análise foi motivada por uma observação qualitativa direta nos dados: as queries do Claude frequentemente citam um atributo bem específico do produto (cor, material, acabamento) que não está no título, mas sim pinçado de dentro da extensa lista de especificações técnicas do produto (ex.: um sofá com várias opções de cor registradas na ficha técnica — `upholsterycolor : teal|upholsterycolor : sand|upholsterycolor : gray|upholsterycolor : chocolate` — vira, na query do Claude, "**teal** l-shaped sectional", tratando uma das várias cores possíveis como se fosse *a* cor do produto). Quantificamos essa observação contando, em cada condição, quantas queries citam uma palavra de cor/material e, dessas, quantas citam uma cor que não aparece no título do produto (ou seja, que só poderia ter vindo da descrição/especificações):

| Condição | Queries com cor/material | Cor ausente do título (veio das especificações) |
|---|---|---|
| claude_few | 37,0% | 30,6% |
| claude_one | 47,3% | 40,5% |
| qwen_few | 5,3% | 1,3% |
| qwen_one | 7,2% | 1,1% |

A diferença é de ordem de grandeza: o Claude cita uma cor "invisível" (presente só nas especificações técnicas, não no nome do produto) em até 40% de todas as suas queries, contra ~1% no Qwen — quase 30-40x mais frequente. Essa é a explicação mecanística mais concreta encontrada para a superioridade do Qwen: o Claude ensina o modelo, durante o fine-tuning, a associar combinações hiper-específicas de atributo+produto (muitas vezes pinçadas de forma até arbitrária, quando o produto tem múltiplas variantes de cor) que não refletem o padrão real de busca de clientes — enquanto o Qwen produz queries estruturalmente mais alinhadas ao nível de especificidade de uma busca real, mesmo cometendo ocasionalmente erros pontuais de outra natureza (como confundir a categoria do produto).

## Limitações e Trabalhos Futuros

A superioridade estatística do Qwen sobre o Claude na geração de queries sintéticas (confirmada pelos 80/80 testes de Wilcoxon significativos, robustos à escolha de teste estatístico) encontrou, nesta investigação, uma explicação mecanística concreta e quantificada: a injeção sistemática de atributos técnicos hiper-específicos (cor, material) nas queries do Claude, em taxa muito superior à do Qwen, criando um padrão de treino que não reflete o comportamento real de busca. Das hipóteses testadas:

1. **Comprimento das queries**: confirmada — o Qwen gera queries mais curtas e mais próximas do padrão real.
2. **Sobreposição de vocabulário com queries reais**: não confirmada como diferenciador — o Claude apresenta sobreposição maior, não o Qwen.
3. **Sobreposição de vocabulário com o catálogo de produtos**: não confirmada como diferenciador entre LLM e SLM — a variação observada está associada à condição de prompt (few vs. one-shot), não ao modelo gerador.
4. **Injeção de atributos específicos não presentes no título**: confirmada e quantificada — o Claude faz isso em taxa 30-40x maior que o Qwen, oferecendo o mecanismo mais direto encontrado para explicar por que o fine-tuning com dados do Claude pode inclusive piorar o modelo em relação ao baseline sem fine-tuning (ver seção "Teste de Significância — Fine-tunado vs. Baseline e BM25").

Essa explicação, embora bem sustentada pelos dados, ainda é correlacional — não foi testada de forma causal/controlada (por exemplo, removendo artificialmente menções de atributo das queries do Claude e reavaliando o fine-tuning resultante) dentro do escopo deste trabalho, ficando como direção natural para investigação futura.

Chama atenção também o fato de que a condição com **menor** sobreposição com o produto (`qwen_one`, ~89% no WANDS) obteve o **melhor** desempenho de fine-tuning, sugerindo que menor fidelidade literal ao texto do produto pode, paradoxalmente, favorecer um treino que generaliza melhor — possivelmente porque queries excessivamente literais (incluindo as que citam atributos hiper-específicos) criam pares âncora-positivo "fáceis demais" ou estruturalmente diferentes do padrão real, com menor sinal de aprendizado semântico genuíno que de fato transfere para consultas reais.
