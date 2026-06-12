import streamlit as st
from agent import answer_question, memory


st.title("Healthcare FAQ AI Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.title("Agent Inspector")
st.sidebar.subheader("Conversation Stats")
st.sidebar.write("Messages:", len(st.session_state.messages))

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a healthcare FAQ question")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    result = answer_question(question)

    st.sidebar.subheader("Safety")
    st.sidebar.write("High Risk:", result["is_high_risk"])
    st.sidebar.write("Matched Keyword:", result["matched_keyword"])

    st.sidebar.subheader("Memory")

    for msg in memory.get_history():
        role = msg["role"]
        content = msg["content"]
        st.sidebar.write(f"{role}: {content}")

    answer = result["answer"]

    if result["is_high_risk"]:
        answer = "⚠️ **High-risk medical question detected.**\n\n" + answer

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)
        st.caption(f"High risk: {result['is_high_risk']}")
        st.caption(f"Matched keyword: {result['matched_keyword']}")