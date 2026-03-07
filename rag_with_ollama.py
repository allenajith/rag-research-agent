import ollama

query = "How does AI help developers?"

context = """
LLMs help developers write code faster.
AI tools can automate repetitive programming tasks.
"""

prompt = f"""
Answer the question using the context.

Context:
{context}

Question:
{query}
"""

response = ollama.chat(
    model="llama3.2:1b",
    messages=[{"role": "user", "content": prompt}]
)

print(response["message"]["content"])