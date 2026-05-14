from typing import Any, Dict
import streamlit as st

@st.cache_resource
def load_app():
    from graph.graph import app
    return app

rag_app=load_app()

st.set_page_config(page_title="AI Engineer Chatbot", layout="centered")
st.title("AI Engineer Chatbot")

with st.sidebar:
    st.subheader("Session")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.pop("messages", None)
        st.rerun()
    
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Ask me anything about AI Engineering!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask a question about AI Engineering...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = rag_app.invoke({"question": prompt})
            answer = result.get("generation", "").strip()
        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})