from sentence_transformers import SentenceTransformer 

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(sentence):
    """
    Takes a sentence (string)
    Returns its embedding (list of numbers)
    """
    embedding = model.encode(sentence)
    return embedding
