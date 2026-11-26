import streamlit as st
from rag import ask_question


st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄"
)


st.title("📄 PDF RAG Chatbot")
st.write("Ask questions from your uploaded PDF")


if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous chats
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
question = st.chat_input(
    "Ask something about your PDF..."
)


if question:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)


    # Generate answer
    with st.chat_message("assistant"):

        with st.spinner("Searching PDF..."):

            answer = ask_question(question)

            st.write(answer)


    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )