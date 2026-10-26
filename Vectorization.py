import ollama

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

result = ollama.embed(
    model="embeddinggemma", # Model for vectorization
    input=""
)

embedding = result["embeddings"][0] # Get the first vector for the test

print(len(embedding)) # If it works it should return 768
print(embedding[:5]) # Get the first 5 element

chunk_size = 1000 # Number of characters before converting
overlap = 200 # Number of characters that appears in both chunk

for collection_name, content in table_contents.items():
    chunks = []

    chunk_steps = chunk_size - overlap # Calculate the needed distance for the overlap

    for i in range(0, len(content), chunk_steps):
        chunk = content[i:i + chunk_size] # Slice the chunk startng from i to i + chunk size characters
        chunks.append(chunk)

    print(f"{collection_name}: {len(chunks)} chunks")