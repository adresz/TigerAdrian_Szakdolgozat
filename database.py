import chromadb

from config import chroma_path, collections

chroma_client = chromadb.PersistentClient(
    path = str(chroma_path)
)

# Create collections if they dont exist yet
def initialize_database():
    
    for collection_name in collections.values():
        collection = chroma_client.get_or_create_collection(
            name = collection_name,
            embedding_function = None,
            configuration = {"hnsw": {"space": "cosine"}},
        )

def get_collection(collection_name):

    return chroma_client.get_or_create_collection(
        name = collection_name,
        embedding_function = None,
        configuration = {"hnsw": {"space": "cosine"}},
    )
