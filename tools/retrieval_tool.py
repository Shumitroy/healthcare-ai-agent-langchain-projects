from rag_pipeline import (
    load_knowledge_base,
    split_documents,
    create_vector_store,
    retrieve_context,
)


def run_retrieval(question: str):
    docs = load_knowledge_base()
    chunks = split_documents(docs)
    vector_store = create_vector_store(chunks)
    retrieved_results = retrieve_context(question, vector_store)

    return retrieved_results