from sentence_transformers import SentenceTransformer 

model = SentenceTransformer("all-MiniLM-L6-v2")

sentence = "LLMs help developers write code faster"

def get_embedding(sentence):
    """
    Takes a sentence (string)
    Returns its embedding (list of numbers)
    """
    embedding = model.encode(sentence)
    return embedding

embedding = get_embedding(sentence)

'''
print("Sentence:")
print(sentence)
print("\nNumber of values in embedding: ",len(embedding))
print("\nFirst 5 numbers in embedding:")
print(embedding[:5])
'''
