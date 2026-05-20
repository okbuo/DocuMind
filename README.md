# DocuMind

AI-powered document intelligence platform for extraction, understanding, search, automation, and collaboration.

GitHub: https://github.com/okbuo/documind

---

## Overview

DocuMind is a production-grade SaaS system for intelligent document processing using OCR, LLMs, embeddings, and retrieval-augmented generation (RAG). It enables users to upload documents, extract structured data, generate AI summaries, perform semantic search, and collaborate in real time.

---

## Tech Stack

Backend: :contentReference[oaicite:0]{index=0}  
Frontend: Next.js (TypeScript)  
UI: Tailwind CSS + shadcn/ui  
Database: PostgreSQL + pgvector  
Cache & Queue: Redis + Celery  
Realtime: WebSockets  
AI: OCR + LLM + Embeddings + RAG pipelines  
Infrastructure: Docker + Kubernetes  

---

## Features

### Document Intelligence
- OCR processing for PDFs and images
- Structured data extraction
- Automatic document classification
- Smart tagging system

### AI Capabilities
- Document summarization
- Semantic search using vector embeddings
- RAG-based question answering
- Entity extraction
- Multilingual support

### Search System
- Full-text search
- Vector search (pgvector)
- Hybrid ranking (keyword + semantic)
- Fuzzy matching
- Relevance scoring

### Collaboration
- Real-time document editing
- Live cursors
- Comments and annotations
- Activity tracking

### Authentication & Security
- JWT authentication
- Refresh token rotation
- Role-Based Access Control (RBAC)
- Multi-Factor Authentication (MFA)
- API key management
- Rate limiting

### Billing
- Stripe subscription billing
- Usage-based plans
- Tiered pricing system

### Observability
- Structured logging
- Prometheus metrics
- Grafana dashboards
- Sentry error tracking
- Audit logs

---

## System Architecture

Frontend (Next.js)  
↓  
FastAPI API Gateway  
↓  
Auth Service | Document Service | AI Service  
↓  
PostgreSQL + pgvector  
Redis (cache + queue)  
S3-compatible object storage  

---

## AI Pipeline

1. Document upload  
2. OCR extraction  
3. Text normalization  
4. Chunking strategy  
5. Embedding generation  
6. Vector storage (pgvector)  
7. Hybrid retrieval (keyword + semantic)  
8. LLM response generation  
9. Structured output formatting  

---

## Backend Modules

- Authentication Service  
- Document Ingestion Service  
- OCR Service  
- Embedding Service  
- Search Service  
- AI Agent Service  
- Billing Service  
- Notification Service  
- Audit Logging Service  

---

## Frontend Modules

- Dashboard  
- Document Explorer  
- Drag & drop upload system  
- AI chat interface  
- Semantic search interface  
- Analytics dashboard  
- Settings page  
- Billing page  
- Admin panel  

---

## API Endpoints

### Authentication
- POST /auth/register  
- POST /auth/login  
- POST /auth/refresh  

### Documents
- POST /documents/upload  
- GET /documents  
- GET /documents/{id}  
- DELETE /documents/{id}  

### AI
- POST /ai/summarize  
- POST /ai/query  
- POST /ai/extract  

### Search
- GET /search?query=  

---

## Environment Variables

DATABASE_URL=  
REDIS_URL=  
JWT_SECRET=  
OPENAI_API_KEY=  
STRIPE_SECRET_KEY=  
S3_BUCKET=  
S3_ACCESS_KEY=  
S3_SECRET_KEY=  
SENTRY_DSN=  

---

# License

## Non-Commercial License

This project is provided for personal, educational, and non-commercial use only.

You are NOT allowed to:

- Sell this software
- Use this software in commercial products
- Monetize content generated directly with this software
- Redistribute modified versions for commercial purposes

Commercial use requires explicit written permission from the author.

---

## Disclaimer

This software is provided "as is", without warranty of any kind.
The author is not responsible for any damages or misuse resulting from the use of this software.


## Author

okbuo - github
