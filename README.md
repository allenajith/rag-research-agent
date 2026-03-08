RAG-Based Research AI Agent

A simple Retrieval-Augmented Generation (RAG) AI agent built with:

PostgreSQL + pgvector for vector search

Sentence Transformers for embeddings

Ollama for local LLM inference

Python for orchestration

The system retrieves relevant documents from a vector database and uses a local LLM to generate answers based only on the retrieved context.

Features:

1.Document ingestion with embeddings

2.Semantic search using PostgreSQL + pgvector

3.Context-aware question answering

4.Fully local LLM inference with Ollama

Architecture:

User Question
      ↓
Embedding Model (Sentence Transformers)
      ↓
Vector Search (PostgreSQL + pgvector)
      ↓
Retrieve Relevant Documents
      ↓
Send Context to LLM (Ollama / Mistral)
      ↓
Generate Answer

Requirements:

1.Python 3.10+

2.Docker

3.PostgreSQL with pgvector

4.Ollama

Setup:

1. Install dependencies

pip install -r requirements.txt

2. Start PostgreSQL with pgvector

Note: The database credentials above are only for local development.

Example Docker command:

docker run -d \
  --name ai-postgres \
  -e POSTGRES_USER=ai_user \
  -e POSTGRES_PASSWORD=ai_pass \
  -e POSTGRES_DB=ai_db \
  -p 5432:5432 \
  ankane/pgvector
  
3. Install and run Ollama

Install Ollama:

https://ollama.com

Pull the Mistral model:

ollama pull mistral

4. Ingest documents

python ingest_documents.py

This generates embeddings and stores them in PostgreSQL.

5. Ask questions

python agent.py

Example:

Ask a question: How does AI help developers code?

Output:

Retrieved Documents:
0.88 : Artificial intelligence is a field of computer science...

Answer:
AI helps developers write code by generating code snippets,
explaining programming concepts, suggesting bug fixes,
and assisting with documentation.

Example Workflow:

1.Add documents to the documents/ folder

2.Run the ingestion script

3.Ask questions through the agent

4.The system retrieves relevant context and generates answers

Tech Stack:

Python

PostgreSQL

pgvector

Sentence Transformers

Ollama

Mistral LLM
