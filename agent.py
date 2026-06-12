from tools.safety_tool import run_safety_check
from tools.retrieval_tool import run_retrieval
from tools.answer_tool import build_answer
from memory.chat_memory import ChatMemory

memory = ChatMemory()

def build_context(retrieved_results, threshold=1.2):
    if len(retrieved_results) == 0:
        return None

    best_doc, best_score = retrieved_results[0]

    if best_score > threshold:
        return None

    content = best_doc.page_content

    lines = content.split("\n")

    clean_lines = []

    for line in lines:
        line = line.strip()

        if line.startswith("#"):
            continue

        if line == "":
            continue

        clean_lines.append(line)

    cleaned_context = "\n".join(clean_lines)

    if cleaned_context.strip() == "":
        return None

    return cleaned_context


def answer_question(question: str) -> dict:
    memory.add_user_message(question)
    risk_result = run_safety_check(question)
    retrieved_results = run_retrieval(question)
    context = build_context(retrieved_results)

    result = build_answer(question, risk_result, context)
    short_answer = result["answer"].split("\n\n")[0]
    memory.add_agent_message(short_answer)
    return result


if __name__ == "__main__":
    question = "Can I stop taking my medication if I feel better?"
    result = answer_question(question)

    print(result["answer"])
    print("\nChat History:")
    print(memory.get_history())