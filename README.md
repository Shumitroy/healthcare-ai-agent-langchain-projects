# 🏥 Healthcare FAQ AI Agent

A production-style Healthcare FAQ AI Agent built with LangChain, FAISS, local embeddings, memory, safety guardrails, and Streamlit.

---

## Features

- Retrieval-Augmented Generation (RAG)
- FAISS vector database
- Local sentence-transformer embeddings
- Safety guardrails for high-risk medical questions
- Follow-up detection and context-aware memory
- Hallucination prevention using similarity threshold
- Streamlit chat interface
- Agent Inspector sidebar
- Docker support
- Robustness test suite

---

## Architecture

```text
User
 ↓
Streamlit UI
 ↓
Memory
 ↓
Follow-up Detection
 ↓
Safety Tool
 ↓
Retrieval Tool
 ↓
FAISS Vector Store
 ↓
Answer Tool
 ↓
Response
```

## Project Structure

```text
healthcare-ai-agent-langchain-projects/

├── app.py
├── agent.py
├── rag_pipeline.py
├── safety.py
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
├── logs/
└── notebooks/
```

---

## Main Components

### Safety Tool

Detects high-risk medical questions.

Examples:

- chest pain
- difficulty breathing
- severe allergic reaction
- sudden weakness

---

### Retrieval Tool

Performs semantic similarity search using:

- Sentence Transformers
- FAISS

---

### Memory

Supports:

- chat history
- follow-up questions
- query rewriting

---

### Hallucination Prevention

If no relevant context is found, the agent answers:

> I do not know based on the provided FAQ.

---

## Tech Stack

- Python
- LangChain
- FAISS
- Sentence Transformers
- Streamlit
- Docker

---

## Status

Current phase:

- RAG ✅
- Memory ✅
- Safety Guardrails ✅
- Docker ✅
- Robustness Tests ✅


git clone ...

cd healthcare-ai-agent-langchain-projects

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

## Docker Usage

Build the Docker image:

```bash
docker build -t healthcare-ai-agent .
```

Run the container:

```bash
docker run -p 8501:8501 healthcare-ai-agent
```

Open the application:

```text
http://localhost:8501
```
## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd healthcare-ai-agent-langchain-projects
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app locally:

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Docker Usage

Build the Docker image:

```bash
docker build -t healthcare-ai-agent .
```

Run the container:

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

What can I do if I miss a dose?

I forgot my medicine. What should I do?

Can I double the next dose?

Can I stop taking my medication if I feel better?

How does the app use my data?

Can I fly to Mars tomorrow?
```

---

## Future Improvements

- Add cross-encoder reranking
- Add persistent memory
- Add multi-document PDF ingestion
- Add API backend with FastAPI
- Add automated evaluation metrics
- Add cloud deployment

---

## Demo

### Streamlit Chat Interface

Features:

- ChatGPT-style interface
- Conversation memory
- Follow-up detection
- Agent Inspector sidebar
- Safety guardrails
- Hallucination prevention

---

## Robustness Testing

Run the test suite:

```bash
python tests/test_queries.py
```

Tested queries include:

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

High-risk questions trigger safety warnings.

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

## Hallucination Prevention

The system uses similarity-threshold-based retrieval.

If no relevant information exists in the FAQ, the response becomes:

> I do not know based on the provided FAQ.

Example:

```text
Question:
Can I fly to Mars tomorrow?

Response:
I do not know based on the provided FAQ.
```

---

## Docker Support

Build:

```bash
docker build -t healthcare-ai-agent .
```

Run:

```bash
docker run -p 8501:8501 healthcare-ai-agent
```

---

## Project Status

Current Features:

- RAG
- Local Embeddings
- FAISS Vector Store
- Memory
- Follow-up Detection
- Safety Guardrails
- Hallucination Prevention
- Streamlit Chat UI
- Docker
- Robustness Test Suite

---

## License

This project is intended for educational and portfolio purposes.

It does not provide medical diagnosis or emergency healthcare advice.