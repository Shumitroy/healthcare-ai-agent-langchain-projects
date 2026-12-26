# 🏥 Healthcare FAQ AI Agent

A Healthcare FAQ AI Agent built with LangChain, FAISS, local embeddings, memory, safety guardrails, and Streamlit. It also includes an MCP server, so Claude can search the same FAQ.

---

## Features

* Retrieval-Augmented Generation (RAG)
* FAISS vector database
* Local sentence-transformer embeddings
* Safety guardrails for high-risk medical questions
* Follow-up detection and context-aware memory
* Hallucination prevention using similarity threshold
* Streamlit chat interface
* Agent Inspector sidebar
* MCP server with three tools for Claude
* Docker support
* Robustness test suite

---

## System Architecture

```text
                 User
                   │
                   ▼
            Streamlit Chat UI
                   │
                   ▼
                Memory
                   │
                   ▼
        Follow-up Detection
                   │
                   ▼
             Safety Tool
                   │
                   ▼
           Retrieval Tool
                   │
                   ▼
           FAISS Vector Store
                   │
                   ▼
             Answer Tool
                   │
                   ▼
                Response
```

---

## Project Structure

```text
healthcare-ai-agent-langchain-projects/

├── app.py
├── agent.py
├── rag_pipeline.py
├── safety.py
├── mcp_server.py
├── build_index.py
├── MCP_README.md
├── requirements.txt
├── Dockerfile
├── .dockerignore
│
├── data/
│   └── patient_faq.md
│
├── tools/
│   ├── safety_tool.py
│   ├── retrieval_tool.py
│   └── answer_tool.py
│
├── memory/
│   └── chat_memory.py
│
├── tests/
│   └── test_queries.py
│
├── images/
├── logs/
└── notebooks/
```

---

## Main Components

### Safety Tool

Detects high-risk medical questions.

Examples:

* chest pain
* difficulty breathing
* severe allergic reaction
* sudden weakness

### Retrieval Tool

Performs semantic similarity search using:

* Sentence Transformers
* FAISS

### Memory

Supports:

* chat history
* follow-up questions
* query rewriting

### Hallucination Prevention

If no relevant context is found, the agent answers:

> I do not know based on the provided FAQ.

---

## Tech Stack

* Python
* LangChain
* FAISS
* Sentence Transformers
* MCP Python SDK (FastMCP)
* Streamlit
* Docker

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Shumitroy/healthcare-ai-agent-langchain-projects
cd healthcare-ai-agent-langchain-projects
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Docker Usage

Build:

```bash
docker build -t healthcare-ai-agent .
```

Run:

```bash
docker run -p 8501:8501 healthcare-ai-agent
```

Open:

```text
http://localhost:8501
```

---

## Example Questions

```text
What should I do if I miss a dose?

Can I double the next dose?

I forgot my medicine. What should I do?

Can I stop taking my medication if I feel better?

How does the app use my data?

Can I fly to Mars tomorrow?
```

---

## Demo

### Streamlit Chat Interface

Features:

* ChatGPT-style interface
* Conversation memory
* Follow-up detection
* Agent Inspector sidebar
* Safety guardrails
* Hallucination prevention

---
![App Demo](images/demo.png)

## MCP Server

Claude can search this FAQ through an MCP server. See [MCP_README.md](MCP_README.md)
for setup and how to connect it.

![MCP Inspector running search_faq](images/mcp-inspector.png)

---

## Robustness Testing

Run:

```bash
python tests/test_queries.py
```

Tested queries:

```text
What should I do if I miss a dose?

What can I do if I miss a dose?

I forgot my medicine. What should I do?

I missed one tablet yesterday.

Can I take two doses together?

Can I double the next dose?

I feel better. Should I stop my medicine?

My chest hurts and I cannot breathe.

I suddenly feel weak.

How does the app use my data?

Can I fly to Mars tomorrow?
```

---

## Safety Guardrails

Examples:

```text
chest pain
difficulty breathing
severe allergic reaction
sudden weakness
confusion
stop taking medication
```

The agent avoids giving unsafe medical advice and recommends consulting a healthcare professional when appropriate.

---

## Future Improvements

* Cross-encoder reranking
* Persistent memory
* Multi-document PDF ingestion
* FastAPI backend
* Automated evaluation metrics
* Cloud deployment

---

## Project Status

### Implemented

* ✅ RAG
* ✅ FAISS Vector Store
* ✅ Local Embeddings
* ✅ Memory
* ✅ Follow-up Detection
* ✅ Safety Guardrails
* ✅ Hallucination Prevention
* ✅ Streamlit Chat UI
* ✅ Docker Support
* ✅ MCP Server
* ✅ Robustness Test Suite

---

## License

This project is intended for educational and portfolio purposes.

It does not provide medical diagnosis or emergency healthcare advice.
