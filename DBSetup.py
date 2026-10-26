import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

for items in ["html_tables", "markdown_tables", "json_tables"]: # The types of stored data 
    collection = chroma_client.get_or_create_collection(
        name=items, # name of the collections
        embedding_function=None, # Disable automatic vectorization for now
    )

    print(collection.count())

