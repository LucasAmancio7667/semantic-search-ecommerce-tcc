# Validação por Amostragem — Few-shot vs. One-shot (Claude vs. Qwen)

Este documento descreve a amostra montada para validação manual dos datasets de
queries sintéticas, a ser revisada com o orientador antes de avançar para a
etapa de fine-tuning dos embeddings.

## Objetivo

Depois de gerar o dataset completo de queries sintéticas nas 4 combinações de
modelo e estratégia de prompt (Claude e Qwen, few-shot e one-shot), é preciso
uma verificação de qualidade antes de usar esses dados para treino. Como
revisar ~97 mil linhas por dataset manualmente é inviável, foi extraída uma
amostra aleatória pequena, com os mesmos produtos nas 4 condições lado a lado,
para facilitar a comparação direta.

## Metodologia

- 30 produtos sorteados aleatoriamente (seed fixa = 123, reprodutível)
- Sorteio feito a partir da interseção dos produtos presentes nos 4 datasets
  completos (ou seja, produtos para os quais todas as 4 combinações geraram
  uma query com sucesso)
- Para cada produto, a planilha mostra: id, fonte (`wands`/`home_depot`),
  título, descrição (resumida) e as 4 queries geradas:
  - `claude_fewshot`
  - `claude_oneshot`
  - `qwen_fewshot`
  - `qwen_oneshot`
- Colunas em branco (`*_ok` e `observacoes`) para marcar a avaliação manual
  durante a reunião

## Amostra

A versão completa e editável (com as colunas em branco para marcar a
avaliação durante a reunião) está em
`data/synthetic/amostra_validacao_levy.xlsx` (fora do versionamento, junto
com os demais dados gerados). A tabela abaixo é a mesma amostra, para
referência rápida sem precisar abrir a planilha.

| ID | Fonte | Produto | Claude (few-shot) | Claude (one-shot) | Qwen (few-shot) | Qwen (one-shot) |
|---|---|---|---|---|---|---|
| 100218 | home_depot | Sun Joe 14 in. 12 Amp Lawn Electric Mower | lightweight electric lawn mower | lightweight electric lawn mower for small yard | sun joe lawn mower | electric lawn mower |
| 107020 | home_depot | Water Heater Straps | water heater earthquake strap | earthquake strap for water heater | water heater straps | water heater straps |
| 107264 | home_depot | Rust-Oleum Professional 15 oz. Flat Fluorescent-Green Invert | fluorescent green marking paint | line marking paint green | green marking paint | marking paint for gravel |
| 109196 | home_depot | Carol Brand 250 ft. 12-Gauge 3 Conductor Portable Power SJOO | outdoor extension cord 250 ft | outdoor 12 gauge extension cord 250 ft | power cord | power cord for portable tools |
| 114818 | home_depot | Makita 6.4 oz. Synthetic 2-Cycle Fuel Mix | two stroke engine oil for chainsaw | two stroke engine oil for chainsaw | fuel | fuel mix for makita power tools |
| 117812 | home_depot | Hampton Bay 30x18x12 in. Hampton Wall Cabinet in Medium Oak | kitchen wall cabinet oak | kitchen wall cabinet oak | hampton bay cabinet | wall cabinet with oak construction |
| 120048 | home_depot | Werner Steel Adjustable Roof Bracket | roof ladder bracket adjustable | adjustable roof bracket for steep pitch | roof bracket | roof bracket |
| 120107 | home_depot | TRUporte 3010 Series 1-Lite Tempered Frosted Glass Composite | frosted glass closet doors | frosted glass bifold closet door | tempered glass door | frosted glass composite interior closet |
| 120486 | home_depot | Graham &amp; Brown 56 sq. ft. Harlow Teal Wallpaper | teal striped wallpaper | teal textured stripe wallpaper | wallpaper | wallpaper for harlow teal |
| 129886 | home_depot | Blanco Stellar Undermount Stainless Steel 28 in. 0-Hole Supe | undermount stainless steel kitchen sink single bowl | quiet undermount stainless sink single bowl | stainless steel sink | stainless steel undermount sink |
| 134841 | home_depot | KOHLER Conical Bell Vessel Sink in White | white vessel sink | white round bathroom vessel sink | vessel sink | sink conical bell white |
| 149320 | home_depot | Custom Building Products Polyblend #180 Sandstone 10.5 oz. S | sandstone tile caulk | sandstone tile caulk for shower | polyblend caulk | caulk for bathroom |
| 155505 | home_depot | Belknap Hill Trading Post Wooden Cornhole Toss Game Set with | cornhole game set royal blue | cornhole bean bag toss game | cornhole set | cornhole toss game set with royal blue and white bags |
| 158613 | home_depot | Klein Tools Dual-Cartridge Radial Stripper | coax cable stripper tool | coax cable stripper for left or right handed use | radial stripper | radial stripper |
| 161998 | home_depot | EMCO 32 in. x 80 in. 300 Series White Self-Storing Storm Doo | white storm door with screen | white storm door with screen | storm door | self-storing storm door |
| 179293 | home_depot | Porter-Cable 16-Gauge Finish Nail Project Pack (900 per Box) | assorted finish nails 900 pack | brad nails assorted sizes bulk pack | porter cable nails | project pack for nails |
| 179832 | home_depot | Solar 1-Light Black LED Glass Chandelier Light | outdoor solar chandelier | outdoor solar chandelier | solar chandelier | chandelier with black glass lens |
| 202766 | home_depot | Hampton Bay 12x30x.25 in. Matching Wall End Panel in Cognac | cognac kitchen cabinet end panel | cognac kitchen cabinet end panel | end panel | end panel for cabinets |
| 688 | wands | zurique resin pot planter | resin planter with drainage holes | outdoor resin planter with saucer | resin planter | pot planter |
| 10285 | wands | 14/16/20/22 feet indoor and outdoor inflatable blow up mega  | inflatable outdoor movie screen | inflatable outdoor movie screen with blower | movie projector screen | movie projector screen for indoor and outdoor use |
| 18174 | wands | hamilton beach 4 qt . programmable slow cooker | programmable slow cooker with timer | slow cooker with timer and ceramic insert | slow cooker | slow cooker with timer |
| 18249 | wands | veans upholstered wingback arm chair | velvet wingback accent chair | velvet red wingback chair | wingback chair | wingback armchair |
| 19987 | wands | maurertown wingback task chair | velvet task chair with wheels | velvet office chair with wheels | wingback chair | task chair with ottoman |
| 25509 | wands | brittany coffee table with storage | mid-century coffee table with shelf | coffee table with bottom shelf storage | coffee table with storage | brittany coffee table with drawers |
| 30475 | wands | contempra wall mount toilet paper holder | brushed gold toilet paper holder | brushed gold toilet paper holder | wall mount toilet paper holder | wall mount toilet paper holder |
| 31685 | wands | matos tufted upholstered sleigh bed | blue velvet sleigh bed | velvet sleigh bed queen blue | matte leather recliner | sleigh bed |
| 35337 | wands | glen arbor 3 door accent cabinet | three door accent cabinet with turned legs | small black entryway cabinet with drawers | accent cabinet | accent cabinet with doors |
| 36464 | wands | 6 pair shoe storage bench | shoe bench with storage | shoe bench with storage | shoe storage bench | shoe storage bench |
| 40560 | wands | rectangular velvet throw pillow | velvet lumbar pillow with insert | velvet lumbar pillow for reading | velvet throw pillows | throw pillow with velveteen pattern |
| 41119 | wands | 10 ft. w x 2 ft. d aluminum pergola | wall mounted white aluminum pergola | wall mounted white metal pergola patio | aluminum pergola | aluminum pergola |

## Contexto — tamanho dos datasets completos

| Dataset | Linhas |
|---|---|
| Claude (few-shot) | 97.567 |
| Claude (one-shot) | 97.565 |
| Qwen (few-shot) | 97.655 |
| Qwen (one-shot) | 97.655 |

Pequenas diferenças entre os totais do Claude e do Qwen se devem a casos
raros em que a API de batch da Anthropic retornou uma resposta sem texto
(inferência local do Qwen não tem essa limitação).

## Próximos passos

- Revisar a amostra com o orientador durante a reunião
- Com base na avaliação, decidir qual(is) combinação(ões) de modelo/estratégia
  seguem para a etapa de fine-tuning dos embeddings
