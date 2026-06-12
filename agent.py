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

    return best_doc.page_content

def rewrite_query_with_memory(question: str) -> str:
    if not is_follow_up(question):
        return question
    
    history = memory.get_history()

    if len(history) == 0:
        return question

    last_user_messages = [
        msg["content"] for msg in history
        if msg["role"] == "user"
    ]

    if len(last_user_messages) == 0:
        return question

    previous_question = last_user_messages[-1]

    return previous_question + " " + question

def answer_question(question: str) -> dict:
    memory.add_user_message(question)
    risk_result = run_safety_check(question)
    retrieval_query = rewrite_query_with_memory(question)
    retrieved_results = run_retrieval(retrieval_query)
    context = build_context(retrieved_results)

    result = build_answer(question, risk_result, context)
    short_answer = (
        result["answer"]
        .replace("Based on the provided FAQ:\n\n", "")
        .split(".")[0]
        + "."
    )
    
    memory.add_agent_message(short_answer)
    return result

def is_follow_up(question: str) -> bool:
    follow_up_words = [
        "it",
        "that",
        "this",
        "double",
        "again",
        "same",
        "also"
    ]

    question = question.lower()

    for word in follow_up_words:
        if word in question:
            return True

    return False

if __name__ == "__main__":
    question = "Can I stop taking my medication if I feel better?"
    result = answer_question(question)

    print(result["answer"])
    print("\nChat History:")
    print(memory.get_history())