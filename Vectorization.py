import ollama

# Moved from DBSetup.py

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

result = ollama.embed(
    model="embeddinggemma", # Model for vectorization
    input="Test alma asd" # Input test for first initialization
)

embedding = result["embeddings"][0] # Get the first vector for the test

print(len(embedding)) # If it works it should return 768
print() # Empty line
print(embedding[:5]) # Get the first 5 element

chunk_size = 1000 # Number of characters before converting
overlap = 50 # Number of characters that appears in both chunk
