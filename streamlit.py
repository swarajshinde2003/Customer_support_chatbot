import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"   # Your FastAPI endpoint

st.set_page_config(page_title="Customer Support Chatbot", page_icon="🤖")

st.title("🤖 CSC")

# --- Initialize chat history ---
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display chat history
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.write(msg["content"])

# Chat input
user_input = st.chat_input("Ask your question...")

if user_input:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message immediately
    with st.chat_message("user"):
        st.write(user_input)

    # Call FastAPI
    with st.spinner("Thinking..."):
        try:
            response = requests.post(API_URL, json={"question": user_input})
            data = response.json()

            if "reponse" in data:
                bot_reply = data["reponse"]
            else:
                bot_reply = "Sorry, I couldn't process that."

        except Exception as e:
            bot_reply = f"Error: {str(e)}"

    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    # Display assistant message
    with st.chat_message("assistant"):
        st.write(bot_reply)
        

