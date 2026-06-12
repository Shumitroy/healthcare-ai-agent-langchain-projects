from safety import check_medical_risk


def run_safety_check(question: str) -> dict:
    return check_medical_risk(question)