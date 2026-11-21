from database import initialize_database
from convert import convert_documents
from vectorization import vectorize_documents
from questions import ask_question
from test_questions import questions
from config import llm_models, collections
from results import create_file, save_result
from expected_answers import expected_answers

def main():
    print("------RAG RENDSZER------")

    print("\n1. lépés Dokumentumok konvertálása")
    convert_documents()

    print("\n2. lépés Adatbázis inicializálása")
    initialize_database()

    print("\n3. lépés Dokumentumok vektorizálása")
    vectorize_documents()

    models = [
        llm_models["qwen"],
        # llm_models["llama"],
    ]

    print("\n4. Tesztelés előkészítve")

    table_types = list(collections.keys())
    result_file = create_file()

    for model in models:
        for document, languages in questions.items():
            for language, question_list in languages.items():
                for table_type in table_types:

                    print(f"\nFormátum: {table_type}")
                    print(f"Dokumentum: {document}")
                    print(f"Nyelv: {language}")

                    for index, question in enumerate(question_list):
                        answer, retrieved_id = ask_question(
                            question=question,
                            document = document,
                            table_type=table_type,
                            model=model
                        )

                        print(f"\nKérdés: {question}")
                        print(f"Válasz: {answer}")

                        save_result(result_file, {
                            "modell": model,
                            "dokumentum": document,
                            "nyelv": language,
                            "formátum": table_type,
                            "sorszám": index + 1,
                            "kérdés": question,
                            "elvárt válasz": expected_answers[document][index],
                            "kapott válasz": answer.strip(),
                            "visszakeresett dokumentum": retrieved_id,
                            "visszakeresés sikeres?": "igen" if retrieved_id == document else "nem",
                            "helyesség": "",
                        })




if __name__ == "__main__":
    main()
    