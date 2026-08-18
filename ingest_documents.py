import psycopg
import os
from embeddings import get_embedding
DATA_FOLDER = "data"

def chunk_text(text, chunk_size=80):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

def ingest_documents():
    conn = psycopg.connect(
        host = "localhost",
        port = 5432,
        dbname = "ai_db",
        user = "ai_user",
        password = "ai_pass"
    )
    cur = conn.cursor()

    for filename in os.listdir(DATA_FOLDER):
        filepath = os.path.join(DATA_FOLDER, filename)
        with open(filepath, "r", encoding = "utf-8") as f:
            text = f.read()
            chunks = chunk_text(text)
            for chunk in chunks:
                embedding = get_embedding(chunk).tolist() 
                cur.execute(
                    "INSERT INTO documents(content,embedding) values(%s, %s)",(chunk,embedding)
                )
    conn.commit()
    cur.close()
    conn.close()
