"""MCP server that lets Claude search the healthcare FAQ.

Claude starts this file as a subprocess and talks to it over stdin/stdout.
So never use print() here: stdout is reserved for MCP messages.
"""
from functools import lru_cache

from langchain_community.vectorstores import FAISS
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError

from build_index import INDEX_DIR
from rag_pipeline import get_embeddings, retrieve_context

# "instructions" is sent to the client when it connects.
mcp = FastMCP(
    "healthcare-faq",
    instructions=(
        "Answers come from a small patient FAQ. Use search_faq first. If no "
        "passage answers the question, say you do not know. This is general "
        "information, not medical advice or emergency help."
    ),
)


@lru_cache(maxsize=1)  # Load once, then reuse. A failed load is not cached.
def load_index() -> FAISS:
    """Load the saved FAISS index, or explain how to create it."""
    if not (INDEX_DIR / "index.faiss").exists():
        raise ToolError("FAISS index not found. Run: python build_index.py")

    # LangChain stores the text in a pickle file, and loading a pickle can run
    # code. That is safe here only because build_index.py made it locally.
    return FAISS.load_local(
        str(INDEX_DIR), get_embeddings(), allow_dangerous_deserialization=True
    )


def all_documents() -> list:
    """Return every passage in the index, in the order of the FAQ file."""
    store = load_index()
    ids = store.index_to_docstore_id  # {position: internal id}
    return [store.docstore.search(ids[i]) for i in sorted(ids)]


# @mcp.tool() publishes a function as a tool. The type hints become the input
# schema, and the docstring becomes the description that Claude reads.
@mcp.tool()
def search_faq(query: str, k: int = 3) -> list[dict]:
    """Search the healthcare FAQ by meaning and return the best passages.

    Use this first for questions about medication, symptoms, or the health
    app's data and accounts.

    Args:
        query: The question in plain English, e.g. "I missed a dose".
        k: How many passages to return, from 1 to 10.

    Returns:
        Passages, best first, with doc_id, title, section, source, text and
        score. Score is a distance: LOWER is better. Above about 1.5 the
        passage is usually unrelated. Always check that the text really
        answers the question before using it.
    """
    if not query.strip():
        raise ToolError("The query is empty. Please provide a question.")
    if not 1 <= k <= 10:
        raise ToolError("k must be between 1 and 10.")

    results = retrieve_context(query, load_index(), k=k)
    return [
        {
            "doc_id": doc.metadata["doc_id"],
            "title": doc.metadata["title"],
            "section": doc.metadata["section"],
            "source": doc.metadata["source"],
            "score": round(float(score), 3),  # numpy float -> JSON number
            "text": doc.page_content,
        }
        for doc, score in results
    ]


@mcp.tool()
def get_document(doc_id: str) -> dict:
    """Get one full FAQ entry by its id.

    Args:
        doc_id: An id returned by search_faq or list_topics, e.g.
            "what-should-i-do-if-i-miss-a-dose".

    Returns:
        The entry's doc_id, title, section, source and text.
    """
    for doc in all_documents():
        if doc.metadata["doc_id"] == doc_id.strip():
            return {
                "doc_id": doc.metadata["doc_id"],
                "title": doc.metadata["title"],
                "section": doc.metadata["section"],
                "source": doc.metadata["source"],
                "text": doc.page_content,
            }
    raise ToolError(f"No document with id '{doc_id}'. Use list_topics to see ids.")


@mcp.tool()
def list_topics() -> dict[str, list[dict]]:
    """List everything the FAQ covers, grouped by section.

    Use this when the user asks what the knowledge base contains.

    Returns:
        Section names, each with its entries (doc_id and title).
    """
    topics: dict[str, list[dict]] = {}
    for doc in all_documents():
        entry = {"doc_id": doc.metadata["doc_id"], "title": doc.metadata["title"]}
        topics.setdefault(doc.metadata["section"], []).append(entry)
    return topics


if __name__ == "__main__":
    mcp.run()  # stdio is the default transport
