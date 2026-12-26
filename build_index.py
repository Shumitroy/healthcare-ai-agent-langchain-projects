"""Build the FAISS index once and save it to disk for the MCP server.

Run this again whenever data/patient_faq.md changes:

    python build_index.py
"""
import re
from pathlib import Path

from rag_pipeline import create_vector_store, load_knowledge_base, split_documents

# Absolute paths, because Claude may start the server from any folder.
PROJECT_DIR = Path(__file__).resolve().parent
FAQ_FILE = PROJECT_DIR / "data" / "patient_faq.md"
INDEX_DIR = PROJECT_DIR / ".faiss_index"


def make_doc_id(title: str) -> str:
    """Turn a title into a readable id: 'Can I fly?' -> 'can-i-fly'."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def prepare_chunks() -> list:
    """Load and split the FAQ, then add doc_id, title and source to each chunk."""
    chunks = []
    for chunk in split_documents(load_knowledge_base(str(FAQ_FILE))):
        # A chunk without a section is only the file's main heading: skip it.
        if "section" not in chunk.metadata:
            continue

        # Most chunks have a question. The disclaimer only has a section name.
        title = chunk.metadata.get("question", chunk.metadata["section"])
        chunk.metadata["title"] = title
        chunk.metadata["doc_id"] = make_doc_id(title)
        chunk.metadata["source"] = FAQ_FILE.name
        chunks.append(chunk)
    return chunks


if __name__ == "__main__":
    chunks = prepare_chunks()
    create_vector_store(chunks).save_local(str(INDEX_DIR))
    print(f"Saved {len(chunks)} passages to {INDEX_DIR}")
