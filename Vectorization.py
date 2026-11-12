import ollama
import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

# Moved from DBSetup.py

tables = {
    "html_tables": "converted_documents/NYSE_BABA_2018_150_1.html",
    "markdown_tables": "converted_documents/NYSE_BABA_2018_150_1.md",
    "json_tables": "converted_documents/NYSE_BABA_2018_150_1.json",
}

table_contents = {}

for collection_name, filename in tables.items():
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    table_contents[collection_name] = content

    print("")
    print(f"Collection: {collection_name}")
    print(f"Fájl: {filename}")
    print(f"Hossz: {len(content)} karakter")

for collection_name, content in table_contents.items():
    
    result = ollama.embed(
        model = "embeddinggemma",
        input = content
    )

    embedding = result["embeddings"][0] # Get embeddings from result and store them in variable

    collection = chroma_client.get_or_create_collection(
        name = collection_name,
        embedding_function = None # None because we use embedinggemma and not the built-in function
    )

    collection.upsert(
        ids = [f"NYSE_BABA_2018_150_1"], # Generating unique ID for every chunk, hardcoded file for test
        documents = [content],
        embeddings = [embedding], # Generated vector
        metadatas=[
            {"source": tables[collection_name]} # Source file name
        ]
    )
