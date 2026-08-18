from embeddings import get_embedding
import psycopg
import ollama

def search_documents(query_embedding):

    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="ai_db",
        user="ai_user",
        password="ai_pass"
    )

    cur = conn.cursor()

    cur.execute(
        """
        SELECT content,embedding <-> %s::vector AS distance
        FROM documents
        ORDER BY embedding <-> %s::vector
        LIMIT 10
        """, (query_embedding, query_embedding)
    )
    results = cur.fetchall()

    cur.close()
    conn.close()

    return results


def generate_answer(query, docs):

    context = "\n".join([doc[0] for doc in docs])

    prompt = f"""
    You are a helpful AI assistant.

    Use ONLY the information in the context below to answer the question.

    If the context does not contain the answer, reply:
    "I don't know based on the provided context."

    Context:
    {context}

    Question:
    {query}

    Answer:
    """

    response = ollama.chat(
        model="mistral:latest",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]

def ask_question(query):
    embedding = get_embedding(query).tolist()
    docs = search_documents(embedding)
    answer = generate_answer(query, docs)
    return answer

