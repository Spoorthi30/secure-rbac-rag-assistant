# Secure RBAC RAG Assistant

Enterprise-grade Retrieval Augmented Generation assistant with Role-Based Access Control.

## Features
- JWT Authentication
- Role-Based Access Control (RBAC)
- Metadata Filtering in Qdrant
- Secure Retrieval Pipeline
- Prompt Injection Guardrails
- Groq LLM Integration
- Next.js Frontend
- FastAPI Backend

## Tech Stack
- FastAPI
- Qdrant
- LangChain
- Groq
- Next.js
- Python

## Architecture
User Query → Auth → RBAC → Vector Retrieval → LLM → Response
