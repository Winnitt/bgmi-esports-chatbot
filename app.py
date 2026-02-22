import streamlit as st
from rag import RAG
import pickle

st.set_page_config(page_title="BGMI Esports Chatbot", layout="centered")

col1, col2, col3 = st.columns([1,2,1])

with col2:
    st.image("bgmi.jpg", width=250)

st.markdown(
    "<h2 style='text-align: center;'>Esports AI Assistant</h2>",
    unsafe_allow_html=True
)


with open("chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

rag = RAG(chunks)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Ask about BGMI Esports...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    answer = rag.query(user_input)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)