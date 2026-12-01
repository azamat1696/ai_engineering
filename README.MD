# 🪐 AI Engineering — Learning Portfolio

A hands-on journey through modern AI engineering. This repository documents the
concepts I have built from scratch while following a structured AI Engineering
course — from a streaming chatbot to retrieval-augmented generation and beyond.

> **Status:** 🚧 In progress — the course is ongoing and new projects are added as
> I advance through each module. More planets are on the way.

---

## 🧭 What this repository demonstrates

Each module is a self-contained project that turns a core AI engineering concept
into working, runnable Python code. The goal is not just to call APIs, but to
understand what happens underneath — tokens, embeddings, context windows,
retrieval, and grounded generation.

---

## ✅ Completed Projects

### 1. 🪐 Chatbot — Streaming LLM Assistant
A from-scratch streaming chatbot powered by the **Groq API**.
- Token and tokenizer fundamentals (`tiktoken`, Hugging Face `AutoTokenizer`)
- Conversation history and the system role
- Context-window management via a **sliding window** strategy
- Automatic **conversation summarization** to stay within token budgets
- Live token counting and **cost estimation** per session
- Object-oriented design with a clean, extensible `ChatBot` class
- Real-time streaming responses

### 2. 🪐 Classifier — Sentiment Analysis
Sentiment classification with two complementary approaches.
- LLM-based classification with prompt engineering and few-shot examples
- **Zero-shot classification** using NLI models running locally via
  Hugging Face Transformers (`typeform/distilbert-base-uncased-mnli`)

### 3. 🪐 Embeddings — Semantic Search
Turning text into vectors and measuring meaning.
- Sentence embeddings with **Sentence Transformers** (`all-MiniLM-L6-v2`)
- **Cosine similarity** to measure semantic closeness
- Semantic search over a small corpus

### 4. 🪐 RAG — Chat With Your Own PDFs
A retrieval-augmented generation pipeline over a medical PDF knowledge base.
- PDF ingestion and **data chunking** (`RecursiveCharacterTextSplitter`)
- Embeddings + the **Chroma** vector store (cosine space, persisted locally)
- Deterministic chunk IDs via hashing
- Similarity retrieval with scores
- **Grounded prompting** with strict rules and `[Source N]` citations

---

## 🔭 Coming Next (Course Roadmap)

The following modules are part of the ongoing course and will be added as I
complete them:

- **5. Agent** — Tool-using AI agents with LangChain (web search via Tavily, custom tools, MCP)
- **6. Structured** — Reliable structured output with Pydantic models and JSON schema
- **7. Memory** — Long-term agent memory with checkpointers and PostgreSQL
- **8. Middleware** — Controlling agent behavior (e.g. automatic summarization)
- **9. LangGraph** — Stateful workflows as graphs (write → review → revise loops)
- **10. Multi-Agent** — Supervisor pattern with delegating specialist agents

---

## 🛠️ Tech Stack

| Area | Tools |
|------|-------|
| LLM Provider | Groq API (OpenAI-compatible) |
| Tokenization | `tiktoken`, Hugging Face `AutoTokenizer` |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Vector Store | Chroma |
| Local Models | Hugging Face Transformers (NLI / BERT) |
| Orchestration | LangChain (upcoming modules) |
| Environment | Python, `pipenv`, `python-dotenv` |

---

## ▶️ Getting Started

```bash
# Install dependencies
pipenv install

# Configure your API key
# Create a .env file with: GROQ_API_KEY=your_key_here

# Run a project, e.g. the chatbot
pipenv run python chat_bot.py
```

> Each script is runnable on its own. See the individual files for module-specific
> behavior.

---

## 📁 Project Structure

```
ai_engineering/
├── chat_bot.py           # Streaming chatbot with token & cost tracking
├── sentiment_analysis.py # LLM + local NLI zero-shot classification
├── embedding.py          # Sentence embeddings & semantic search
├── rag.py                # PDF RAG pipeline with Chroma + citations
├── symptoms.pdf          # Sample knowledge base for RAG
└── chroma/               # Persisted vector store
```

---

*Built while learning — and still learning.* 🪐