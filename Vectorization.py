import ollama
from docling.document_converter import DocumentConverter
from config import output_folder, embedding_model, collections
from database import get_collection

def vectorize_documents():
    converter = DocumentConverter()

    file_types = {
        ".pdf": "pdf",
        ".html": "html",
        ".md": "markdown",
        ".json": "json",
    }

    for filename in sorted(output_folder.iterdir()):
        file_type = file_types.get(filename.suffix.lower())

        if file_type is None:
            continue

        collection_name = collections[file_type]

        try:
            if file_type == "pdf":
                result = converter.convert(str(filename))
                content = result.document.export_to_markdown()
            else:
                with open(filename, "r", encoding = "utf-8") as f:
                    content = f.read()
            
            result = ollama.embed(
                model = embedding_model,
                input = content
            )

            embedding = result["embeddings"][0]

            collection = get_collection(collection_name)
            
            collection.upsert(
                ids = [filename.stem],
                documents = [content],
                embeddings = [embedding],
                metadatas = [
                    {"source": filename.name}
                ]
            )

        except:
            print("hiba") 