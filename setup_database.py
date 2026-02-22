import psycopg
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

sentence = "LLMs help developers write code faster"

embedding = model.encode(sentence).tolist()

# Connect to the database
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="ai_db",
    user="ai_user",
    password="ai_pass"
)

cur = conn.cursor()

'''
# Enable vector extension
cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
'''

cur.execute(
    "INSERT INTO documents (content, embedding) VALUES (%s, %s);", 
    (sentence, embedding) #this is the part that inserts the sentence and its embedding into the database
) # Insert the sentence and its embedding into the database

conn.commit()

print("first embedding inserted successfully")

cur.close()
conn.close()