import ollama
import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

question = input("Tegyél fel egy kérdést: ")

result = ollama.embed(
    model = "embeddinggemma",
    input = question
)

question_embedding = result["embeddings"][0]  # Get embeddings from result and store them in variable

collection = chroma_client.get_collection(
    name = "markdown_tables", # Forced collection select for now
    embedding_function = None
)

result = collection.query(
    query_embeddings=[question_embedding], # Search the closest result to the question
    n_results = 3 # 3 most relevant chunks
)

for i, documents in enumerate(result["documents"][0]):
    print(documents) # print original text 