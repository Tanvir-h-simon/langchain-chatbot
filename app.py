import streamlit as st
from chatbot import get_response

st.set_page_config(page_title="LangChain Chatbot")
st.title("LangChain Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear Chat"):
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    result = get_response(question)
    response = result["response"]
    followups = result["followups"]

    with st.chat_message("assistant"):
        st.write(response.answer)
        st.json(response.model_dump())
        st.write("Follow-up Questions")
        st.write(followups)

    st.session_state.messages.append({"role": "assistant", "content": response.answer})
