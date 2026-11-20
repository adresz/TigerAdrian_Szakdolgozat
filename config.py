from pathlib import Path

BASE_DIR = Path(__file__).parent

input_folder = BASE_DIR / "input_documents"
output_folder = BASE_DIR / "converted_documents"
chroma_path = BASE_DIR / "chroma_db"

embedding_model = "embeddinggemma"

llm_models = {
    "qwen": "qwen3:8b",
    "llama": "llama3.1:8b",
}

default_llm = llm_models["qwen"]

collections = {
    "html": "html_tables",
    "markdown": "markdown_tables",
    "json": "json_tables",
    "pdf": "pdf_tables"
}

temperature = 0
top_k = 40
top_p = 0.9
seed = 42
num_ctx = 8192

questions_per_language = 10
language = ["hu", "en"]

num_predict = 256 # max token number