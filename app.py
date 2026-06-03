import os
import streamlit as st
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/ask")

st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("⚙️ Settings")
    st.caption("Powered by LangChain · Pinecone · LangSmith")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state["messages"] = []
        st.rerun()

    st.divider()
    st.markdown("**Backend Status**")
    try:
        health = requests.get(API_URL.replace("/ask", "/"), timeout=3)
        if health.status_code == 200:
            st.success("✅ Backend online")
        else:
            st.warning("⚠️ Backend returned unexpected status")
    except Exception:
        st.error("❌ Backend offline – run `uvicorn main:app --reload` first")

# ── Main chat area ───────────────────────────────────────────────────────────────
st.title("🤖 Customer Support Chatbot")
st.caption("Ask anything about farmer support. Powered by RAG + Pinecone.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Render existing conversation
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Input ────────────────────────────────────────────────────────────────────────
user_input = st.chat_input("Type your question here…")

if user_input:
    # Show user message immediately
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call FastAPI and stream back the response
    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                resp = requests.post(
                    API_URL,
                    json={"question": user_input},
                    timeout=120,
                )
                data = resp.json()
                if "response" in data:
                    bot_reply = data["response"]
                elif "error" in data:
                    bot_reply = f"⚠️ Backend error: {data['error']}"
                else:
                    bot_reply = "Sorry, I couldn't process that request."
            except requests.exceptions.Timeout:
                bot_reply = "⏱️ Request timed out. The model may be busy – please try again."
            except Exception as e:
                bot_reply = f"⚠️ Connection error: {str(e)}"

        st.markdown(bot_reply)

    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})


