# 🧠 AI Chat Backend (RAG + Open Chat) — Complete System

A production-ready backend supporting:

* 🔐 User Authentication (Signup/Login)
* 💬 Open Chat (LLM-only)
* 📄 RAG Chat (chat with uploaded PDFs)
* 🗂 Conversations & Message persistence
* ⚡ FastAPI REST APIs
* 🧠 Local LLM via Ollama (`llama3.2:3b`)
* 🔍 Vector Search via ChromaDB

---

# 🏗️ Architecture Overview

```
Client (Postman / React UI)
        ↓
FastAPI (API Layer)
        ↓
Service Layer
├── Auth Service
├── Chat Service
├── RAG Service
├── LLM Service
        ↓
MongoDB (Users, Conversations, Messages)
        ↓
ChromaDB (Embeddings / Vector Store)
        ↓
Ollama (LLM - llama3.2:3b)
```

---

# 🧰 Tech Stack

| Layer      | Tech                 |
| ---------- | -------------------- |
| Backend    | FastAPI              |
| Database   | MongoDB              |
| Vector DB  | ChromaDB             |
| LLM        | Ollama (llama3.2:3b) |
| Embeddings | HuggingFace MiniLM   |

---

# 🔐 AUTH APIs

---

## 🟢 Signup

```http
POST /auth/signup
```

### Payload:

```json
{
  "username": "ajay",
  "password": "123456"
}
```

### cURL:

```bash
curl -X POST http://localhost:8000/auth/signup \
-H "Content-Type: application/json" \
-d '{"username":"ajay","password":"123456"}'
```

---

## 🟢 Login

```http
POST /auth/login
```

### Payload:

```json
{
  "username": "ajay",
  "password": "123456"
}
```

### Response:

```json
{
  "user_id": "abc123"
}
```

### cURL:

```bash
curl -X POST http://localhost:8000/auth/login \
-H "Content-Type: application/json" \
-d '{"username":"ajay","password":"123456"}'
```

---

# 💬 CONVERSATION APIs

---

## 🟢 Create Conversation

```http
POST /conversations
```

### Payload:

```json
{
  "user_id": "abc123",
  "mode": "open"
}
```

### cURL:

```bash
curl -X POST http://localhost:8000/conversations \
-H "Content-Type: application/json" \
-d '{"user_id":"abc123","mode":"open"}'
```

---

## 🟢 Get Conversations (by user)

```http
GET /conversations/{user_id}
```

### cURL:

```bash
curl http://localhost:8000/conversations/abc123
```

---

## 🟢 Get Single Conversation (chat history)

```http
GET /conversations/get-conversations/{id}
```

### cURL:

```bash
curl http://localhost:8000/conversations/get-conversations/69efa558c35cbf183640b152
```

---

## 🔴 Delete Conversation

```http
DELETE /conversations/{id}
```

### cURL:

```bash
curl -X DELETE http://localhost:8000/conversations/69efa558c35cbf183640b152
```

---

# 📄 DOCUMENT API (RAG)

---

## 🟢 Upload Document

```http
POST /documents
```

### Body: form-data

| Key             | Type       |
| --------------- | ---------- |
| conversation_id | text       |
| file            | file (PDF) |

### cURL:

```bash
curl -X POST http://localhost:8000/documents \
-F "conversation_id=69efa558c35cbf183640b152" \
-F "file=@sample.pdf"
```

### Behavior:

* Extract text from PDF
* Chunk + embed
* Store in ChromaDB
* Attach metadata to conversation
* Switch mode → `rag`

---

# 💬 MESSAGE API

---

## 🟢 Send Message

```http
POST /messages
```

### Payload:

```json
{
  "conversation_id": "69efa558c35cbf183640b152",
  "message": "Summarize this document"
}
```

### cURL:

```bash
curl -X POST http://localhost:8000/messages \
-H "Content-Type: application/json" \
-d '{
  "conversation_id":"69efa558c35cbf183640b152",
  "message":"Summarize this document"
}'
```

---

# 🔄 WORKFLOW

---

## 🟢 Open Chat Flow

```
User → /messages
     → Chat Service
     → LLM (Ollama)
     → Response stored in MongoDB
```

---

## 🟢 RAG Flow (Chat with PDF)

```
1. Upload Document
   → /documents
   → Extract text (PyPDF)
   → Chunk (500/100 overlap)
   → Generate embeddings
   → Store in ChromaDB
   → Tag with conversation_id

2. Ask Question
   → /messages
   → Retrieve relevant chunks (top-k)
   → Filter by conversation_id
   → Build prompt (context + question)
   → LLM generates answer
   → Store response in MongoDB
```

---

# 🧠 RAG STRATEGY

### 📄 Document Processing

* PDF → text extraction
* Chunking (500 size, 100 overlap)
* Embedding using MiniLM

---

### 🔍 Retrieval

* Top-K similarity search
* Filter by `conversation_id`
* Only relevant chunks passed to LLM

---

### 🧾 Prompting

```
Context + Question → LLM
```

Rules:

* No hallucination
* Only answer from context

---

# 💾 DATA MODEL

---

## User

```json
{
  "_id": "...",
  "username": "ajay",
  "password": "123456"
}
```

---

## Conversation

```json
{
  "_id": "...",
  "user_id": "abc123",
  "mode": "rag",
  "documents": [
    {
      "filename": "sample.pdf",
      "uploaded_at": "..."
    }
  ]
}
```

---

## Message

```json
{
  "conversation_id": "...",
  "role": "user | assistant",
  "content": "...",
  "created_at": "..."
}
```

---

# ⚙️ SETUP

```bash
# install dependencies
pip install -r requirements.txt

# run LLM
ollama run llama3.2:3b

# start server
uvicorn app.main:app --reload
```

---

# 🌐 API Docs

```
http://localhost:8000/docs
```

---

# ⚠️ CONSIDERATIONS

* Local vector DB (can scale to Pinecone/Weaviate)
* No auth tokens (basic auth only)
* Can extend to multi-user isolation
* Token limits handled via chunking

---

# 🚀 FUTURE IMPROVEMENTS

* JWT Authentication
* Streaming responses
* Source citations
* Multi-document RAG
* Cloud deployment (AWS/GCP)
* Caching & rate limiting

---

# 🧠 HIGHLIGHTS

* Clean architecture (layered design)
* Scalable RAG implementation
* Conversation-aware retrieval
* Cost-efficient LLM usage

---

# 👨‍💻 Author

Ajay Khatri
