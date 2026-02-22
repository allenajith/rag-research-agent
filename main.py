from embeddings import get_embedding

sentence = "LLMs help developers write code faster"

embedding = get_embedding(sentence)

print("Sentence:")
print(sentence)
print("\nEmbedding length:", len(embedding))
print("\nFirst 5 numbers:")
print(embedding[:5])
