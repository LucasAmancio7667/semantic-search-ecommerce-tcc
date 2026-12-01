# Exemplo único usado no prompt de geração de queries sintéticas na estratégia
# one-shot. Reaproveita o mesmo produto usado no few-shot (sofá com otomano),
# mantendo a mesma regra central (query curta, focada em atributo, sem repetir
# o título) — mas com um único exemplo em vez de seis, pra comparação de
# estratégias de prompt no TCC.

ONE_SHOT_EXAMPLE = {
    "product_id": 1700,
    "title": "enyart 134'' wide reversible modular sofa & chaise with ottoman",
    "description": (
        "dive yourself in this cloud-like comfort, stylish, versatile modular "
        "sectional which sets easily for a variety of custom configurations. "
        "this relaxed silhouette has a large armrest and deep seat for great "
        "comfort."
    ),
    "query": "sofa with ottoman",
}

ONE_SHOT_PRODUCT_IDS = {ONE_SHOT_EXAMPLE["product_id"]}

def build_messages_one_shot(title, description):
    """Monta a lista de mensagens (um único exemplo + produto alvo), na
    estratégia one-shot."""
    return [
        {
            "role": "user",
            "content": (
                f"Produto: {ONE_SHOT_EXAMPLE['title']}\n"
                f"Descrição: {ONE_SHOT_EXAMPLE['description']}"
            ),
        },
        {"role": "assistant", "content": ONE_SHOT_EXAMPLE["query"]},
        {
            "role": "user",
            "content": f"Produto: {title}\nDescrição: {description}",
        },
    ]