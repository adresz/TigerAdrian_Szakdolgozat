import ollama
import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

question = input("Tegyél fel egy kérdést: ")

result = ollama.embed(
    model = "embeddinggemma",
    input = question
)

question_embedding = result["embeddings"][0]  # Get embeddings from result and store them in variable

print(question_embedding[:5])