import psycopg
from embeddings import get_embedding

query = "AI helps developers write code efficiently"

query_embedding = get_embedding(query).tolist() #why tolist()? because the database expects a list of numbers, not a numpy array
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
    SELECT content
    FROM documents
    ORDER BY embedding <-> %s::vector
    LIMIT 3;
    """,
    (query_embedding,)
) # This SQL query retrieves the content of the top 3 documents that are most similar to the query embedding. The <-> operator calculates the distance between the query embedding and the embeddings stored in the database, and orders the results by this distance.
#the distance is calculated using the cosine similarity, which is a common way to measure the similarity between two vectors. The smaller the distance, the more similar the documents are to the query.
#smaller the distance, the more similar the documents are to the query. The LIMIT 3 clause ensures that only the top 3 results are returned.
results = cur.fetchall() #fetchall() returns a list of tuples, where each tuple contains the content of a document

print("\nQuery:", query)
print("\nMost similar documents:\n")

for row in results:
    print("-", row[0])

cur.close()
conn.close()