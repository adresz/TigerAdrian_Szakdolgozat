import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

for items in ["html_tables", "markdown_tables", "json_tables"]: # The types of stored data 
    collection = chroma_client.get_or_create_collection(
        name=items, # name of the collections
        embedding_function=None, # Disable automatic vectorization for now
    )

    print(collection.count())

tables = {
    "html_tables": "converted_documents/01.html",
    "markdown_tables": "converted_documents/01.md",
    "json_tables": "converted_documents/01.json",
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
