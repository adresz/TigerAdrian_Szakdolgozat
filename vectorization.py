import ollama
from config import output_folder, embedding_model, collections
from database import get_collection
import fitz

def vectorize_documents():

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
                with fitz.open(filename) as pdf:
                    content = "\n".join(page.get_text() for page in pdf)
            else:
                with open(filename, "r", encoding = "utf-8") as f:
                    content = f.read()
            
            company_names = {"AMD": "AMD", "META": "Meta", "AMZN": "Amazon"}
            company = company_names[filename.stem.split("_")[1]]

            result = ollama.embed(
                model = embedding_model,
                input = f"title: {company} | text: {content}",
                truncate = False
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

        except Exception as e:
            print(f"Hiba a(z) {filename.name} indexelésekor: {e}")