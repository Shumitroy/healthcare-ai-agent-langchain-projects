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