import ollama

from config import embedding_model, collections, num_predict, temperature, top_k, top_p, seed, num_ctx
from database import get_collection

def ask_question(question, table_type, model, document):

    extensions = {
        "html": ".html",
        "markdown": ".md",
        "json": ".json",
        "pdf": ".pdf"
    }

    source_file = f"{document}{extensions[table_type]}"

    result = ollama.embed(
        model = embedding_model,
        input = question
    )

    question_embedding = result["embeddings"][0]

    collection = get_collection(collections[table_type])

    result = collection.query(
        query_embeddings = [question_embedding],
        n_results = 1,
    )

    context = result["documents"][0][0]
    retrieved_id = result["ids"][0][0]

    response = ollama.chat(
        model = model,
        think = False,
        messages = [
            {
                "role": "system",
                "content":
                    """You are a question answering assistant.
                    Answer using only the provided context.
                    Do not use external knowledge, assumptions or guesses.
                    If the answer can't be found within context clearly state
                    that it wasnt found there. Pay attention to numerical values
                    rows and columns. Always answer in the same language as the question.
                    Keep your answers short and try to go for accurate answer.
                    """
                },
                {
                    "role": "user",
                    "content": f"Context: \n{context}\n\nQuestion:\n{question}"
                }
        ],
        options={
            "num_predict": num_predict,
            "temperature": temperature,
            "top_k": top_k,
            "top_p": top_p,
            "seed": seed,
            "num_ctx": num_ctx,
        }
    )

    return response["message"]["content"], retrieved_id