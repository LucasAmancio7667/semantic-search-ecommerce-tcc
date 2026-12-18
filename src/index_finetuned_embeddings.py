from src.standardize import standardize_wands, standardize_home_depot
from src.add_embeddings import add_embeddings

CONDICOES = ["claude_few", "claude_one", "qwen_few", "qwen_one"]
MODELOS_BASE = ["minilm6", "minilm12", "mpnet", "distilroberta"]

DIMS = {
    "minilm6": 384,
    "minilm12": 384,
    "mpnet": 768,
    "distilroberta": 768,
}

DOCUMENTOS_POR_FONTE = {
    "wands": standardize_wands,
    "home_depot": standardize_home_depot,
}


def indexar_todos():
    for fonte, montar_documentos in DOCUMENTOS_POR_FONTE.items():
        documentos = list(montar_documentos())
        print(f"{fonte}: {len(documentos)} documentos carregados")

        for condicao in CONDICOES:
            for modelo_base in MODELOS_BASE:
                nome_combo = f"{fonte}_{condicao}_{modelo_base}"
                modelo_path = f"models/finetuned/{nome_combo}"
                campo_embedding = f"embedding_finetuned_{condicao}_{modelo_base}"

                print(f"Indexando {campo_embedding} em '{fonte}'...")
                add_embeddings(
                    index_name=fonte,
                    documentos=documentos,
                    modelo_nome=modelo_path,
                    campo_embedding=campo_embedding,
                    dims=DIMS[modelo_base],
                )

    print("Indexação dos 32 modelos fine-tunados concluída.")


if __name__ == "__main__":
    indexar_todos()