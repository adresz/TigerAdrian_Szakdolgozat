from database import initialize_database
from convert import convert_documents
from vectorization import vectorize_documents
from questions import ask_question
from test_questions import questions

def main():
    print("------RAG RENDSZER------")

    print("\n1. lépés Dokumentumok konvertálása")
    convert_documents

    print("\n2. lépés Adatbázis inicializálása")
    initialize_database()

    print("\n3. lépés Dokumentumok vektorizálása")
    vectorize_documents()

    models = [
        llm_models["qwen"],
        # llm_models["llama"],
    ]

    print("\n4. Tesztelés előkészítve")


    
     
if __name__ == "__main__":
    main()
    