from rag_pipeline import (
    load_knowledge_base,
    split_documents,
    create_vector_store,
    retrieve_context,
)
from safety import check_medical_risk


def build_context(retrieved_results, threshold=1.2):
    if len(retrieved_results) == 0:
        return None

    best_doc, best_score = retrieved_results[0]

    if best_score > threshold:
        return None

    return best_doc.page_content


def answer_question(question: str) -> dict:
    risk_result = check_medical_risk(question)

    docs = load_knowledge_base()
    chunks = split_documents(docs)
    vector_store = create_vector_store(chunks)
    retrieved_docs = retrieve_context(question, vector_store)

    context = build_context(retrieved_docs)

    if context is None:
        return {
        "question": question,
        "is_high_risk": risk_result["is_high_risk"],
        "matched_keyword": risk_result["matched_keyword"],
        "answer": "I do not know based on the provided FAQ."
        }

    if risk_result["is_high_risk"]:
        answer = risk_result["message"] + "\n\nRelevant FAQ context:\n" + context
    else:
        answer = "Based on the provided FAQ, here is the most relevant information:\n\n" + context

    return {
        "question": question,
        "is_high_risk": risk_result["is_high_risk"],
        "matched_keyword": risk_result["matched_keyword"],
        "answer": answer,
    }


if __name__ == "__main__":
    question = "Can I stop taking my medication if I feel better?"
    result = answer_question(question)

    print("Question:", result["question"])
    print("High risk:", result["is_high_risk"])
    print("Matched keyword:", result["matched_keyword"])
    print("-" * 50)
    print(result["answer"])