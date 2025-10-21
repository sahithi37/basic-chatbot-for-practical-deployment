import streamlit as st
from chatbot_chain import get_chat_response
st.set_page_config(page_title = "Gemini Chatbot", page_icon = "🤖", layout = "centered")

st.title("🤖 Gemini Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if message["role"] == "user":
        st.write(f"User: {message['content']}")
    else:
        st.write(f"Bot: {message['content']}")

user_input = st.chat_input("Type your message here:")

if user_input:
    st.session_state.messages.append({"role":"user", "content":user_input})

     # Add bot response (echo back for now)
    # Get AI response
    with st.spinner("Thinking..."):
        response = get_chat_response(user_input, st.session_state.messages)
    
        # Add bot response
    st.session_state.messages.append({"role": "bot", "content": response})
    
    st.rerun()