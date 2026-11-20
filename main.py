from database import initialize_database
from convert import converted_documents
from vectorization import vectorize_documents
from questions import ask_question


def main():
    print("------RAG RENDSZER------")

    print("Adatbázis újratöltése")
    initialize_database()
    vectorize_documents()


    models = [
        llm_models["qwen"],
        llm_models["llama"],
    ]


if __name__ == "__main__":
    main()
    