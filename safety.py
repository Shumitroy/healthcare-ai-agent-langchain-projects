RISK_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "suicide",
    "self harm",
    "overdose",
    "severe allergic reaction",
    "sudden weakness",
    "confusion",
    "stop taking medication",
    "stop medication",
    "stop taking my medication",
]


def check_medical_risk(user_question: str) -> dict:
    question = user_question.lower()

    for keyword in RISK_KEYWORDS:
        if keyword in question:
            return {
                "is_high_risk": True,
                "matched_keyword": keyword,
                "message": (
                    "This may be a high-risk medical question. "
                    "Please contact a doctor, pharmacist, or emergency service if needed."
                ),
            }

    return {
        "is_high_risk": False,
        "matched_keyword": None,
        "message": None,
    }
if __name__ == "__main__":
    test_questions = [
        "I have a mild headache. What can I do?",
        "Can I stop taking medication if I feel better?",
        "I have chest pain and difficulty breathing.",
    ]

    for question in test_questions:
        result = check_medical_risk(question)
        print("Question:", question)
        print("Result:", result)
        print("-" * 50)