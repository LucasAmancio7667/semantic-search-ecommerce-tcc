## Análise de Estilo das Queries Sintéticas

Para investigar por que o Qwen (SLM) supera o Claude (LLM) de forma tão consistente, comparamos as queries sintéticas de cada gerador em três dimensões: comprimento, sobreposição de vocabulário com as queries reais, e sobreposição de vocabulário com o catálogo de produtos (título + descrição).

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

Aqui, Claude e Qwen ficam praticamente equivalentes — o que varia de forma consistente é a condição de prompt (few-shot sempre tem sobreposição maior que one-shot, independentemente do gerador), não o tamanho do modelo.

## Limitações e Trabalhos Futuros

A superioridade estatística do Qwen sobre o Claude na geração de queries sintéticas (confirmada pelos 80/80 testes de Wilcoxon significativos) não encontrou uma explicação mecânica completa nas análises de estilo realizadas. Das três hipóteses testadas:

1. **Comprimento das queries**: confirmada — o Qwen gera queries mais curtas e mais próximas do padrão real.
2. **Sobreposição de vocabulário com queries reais**: não confirmada — o Claude apresenta sobreposição maior, não o Qwen.
3. **Sobreposição de vocabulário com o catálogo de produtos**: não confirmada como diferenciador entre LLM e SLM — a variação observada está associada à condição de prompt (few vs. one-shot), não ao modelo gerador.

Chama atenção o fato de que a condição com **menor** sobreposição com o produto (`qwen_one`, ~89%) obteve o **melhor** desempenho de fine-tuning no WANDS, sugerindo que menor fidelidade literal ao texto do produto pode, paradoxalmente, favorecer um treino que generaliza melhor — possivelmente porque queries excessivamente literais criam pares âncora-positivo "fáceis demais", com menor sinal de aprendizado semântico genuíno. Essa hipótese não foi testada diretamente neste trabalho e fica como direção para investigação futura (por exemplo, medindo a dificuldade das triplas de treino via a própria loss de treinamento, ou comparando a entropia lexical das queries entre condições).
