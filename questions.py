import ollama
import chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

table_type = input("Válassz formátumot (html / json / markdown) ").lower()
question = input("Tegyél fel egy kérdést: ")

result = ollama.embed(
    model = "embeddinggemma",
    input = question
)

question_embedding = result["embeddings"][0]  # Get embeddings from result and store them in variable


collection = chroma_client.get_collection(
    name = f"{table_type}_tables", # Forced collection select for now
    embedding_function = None
)

result = collection.query(
    query_embeddings=[question_embedding], # Search the closest result to the question
    n_results = 3 # 3 most relevant chunks
)

context = "\n\n".join(result["documents"][0]) # Get the returned datapart from ChromaDB

response = ollama.chat(
    model = "qwen3:8b",
    think = False, # Set nothinking mode
    messages=[ # Sent message for the model (system prompt)
        {
            "role": "system",
            "content": "Answer in the language of the question, only use the provided context, if cant find answer say couldn't find it"
        },
        { # Send the context and the question to the model
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion:\n{question}"
        }
    ],
    options = {
        "num_predict": 256, # Limit tokens for the answer, decreases answer time and length
    }
)

print("\nVálasz:")
print(response["message"]["content"])