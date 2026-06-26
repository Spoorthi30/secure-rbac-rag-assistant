# Enterprise RAG Chatbot with RBAC & Guardrails

A secure enterprise-grade AI chatbot built using **FastAPI, LangChain, Qdrant, and Groq LLM** that enables employees to query internal company documents using **Retrieval Augmented Generation (RAG)** while enforcing strict access control and security guardrails.

## Features

* Retrieval Augmented Generation (RAG) for context-aware responses
* JWT-based Authentication
* Role-Based Access Control (RBAC)
* Prompt Injection Detection
* Role-Aware PII Protection
* Department-specific document retrieval using Qdrant metadata filtering

## Roles Supported

* Employee → General company policies and FAQs
* Finance → Financial reports, expenses, reimbursements
* HR → Employee records, payroll, attendance
* Marketing → Campaign and sales reports
* Engineering → Technical architecture and development docs
* C-Level → Full access to all documents

## Tech Stack

* Python
* FastAPI
* LangChain
* Qdrant Vector Database
* Groq LLM (Llama 3.3 70B)
* Docker
* JWT Authentication

## Architecture

User → FastAPI API → Guardrails → JWT Auth → RBAC Filter → Qdrant Retrieval → Groq LLM → Response

## Setup

```bash
git clone <repo-url>
cd enterprise-rag-rbac-chatbot
pip install -r requirements.txt
```

Start Qdrant:

```bash
docker run -p 6333:6333 qdrant/qdrant
```

Run FastAPI:

```bash
uvicorn app.main:app --reload
```

## Sample Queries

* What is quarterly revenue?
* Show leave policy
* Show salary of Aadhya Patel

## Key Highlights

This project demonstrates how secure AI systems can be built for enterprise use cases by combining **RAG, RBAC, authentication, and guardrails** to ensure safe and role-aware access to private organizational knowledge.
