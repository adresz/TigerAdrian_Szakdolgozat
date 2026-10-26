import ollama

result = ollama.embed(
    model="embeddinggemma", # Model for vectorization
    input="Test alma asd" # Input test for first initialization
)

embedding = result["embeddings"][0] # Get the first vector for the test

print(len(embedding)) # If it works it should return 768
print() # Empty line
print(embedding[:5]) # Get the first 5 element