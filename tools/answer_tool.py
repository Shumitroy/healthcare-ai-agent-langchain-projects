def build_answer(question: str, risk_result: dict, context: str | None) -> dict:
    if context is None:
        answer = "I do not know based on the provided FAQ."

    elif risk_result["is_high_risk"]:
        answer = risk_result["message"] + "\n\nRelevant FAQ context:\n" + context

    else:
        answer = "Based on the provided FAQ:\n\n" + context

    return {
        "question": question,
        "is_high_risk": risk_result["is_high_risk"],
        "matched_keyword": risk_result["matched_keyword"],
        "answer": answer,
    }