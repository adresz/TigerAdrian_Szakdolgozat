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

chunk_size = 1000 # Number of characters before converting
overlap = 200 # Number of characters that appears in both chunk

for collection_name, content in table_contents.items():
    chunks = []

    chunk_steps = chunk_size - overlap # Calculate the needed distance for the overlap

    for i in range(0, len(content), chunk_steps):
        chunk = content[i:i + chunk_size] # Slice the chunk startng from i to i + chunk size characters
        chunks.append(chunk)
    
    result = ollama.embed(
        model = "embeddinggemma",
        input = chunks
    )

    embeddings = result["embeddings"] # Get embeddings from result and store them in variable

    print(f"Generated embeddings: {len(embeddings)}")
    print(f"Vector dimensions: {len(embeddings[0])}")

    print(f"{collection_name}: {len(chunks)} chunks")

    collection = chroma_client.get_or_create_collection(
        name = collection_name,
        embedding_function = None # None because we use embedinggemma and not the built-in function
    )

    collection.upsert(
        ids = [f"NYSE_BABA_2018_150_1_chunk:{i}" for i in range(len(chunks))], # Generating unique ID for every chunk, hardcoded file for test
        documents = chunks, # Original chunks
        embeddings = embeddings, # Generated vector
        metadatas=[
            {"source": tables[collection_name]} # Source file name
            for _ in chunks
        ]
    )
