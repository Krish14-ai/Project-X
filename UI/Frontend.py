import streamlit as st
from agents.model import ai_model
import json
import os

st.title("Wecome")
st.header("Your Personilized AI assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"],):
        st.markdown(message["content"])

# Chat Directory path 
chat_dir = r'C:\Users\Krish\Downloads\Project-X\Chat_Data'
chat_file_path = os.path.join(chat_dir, "chat_history.json")

# Capture new user input
if prompt := st.chat_input("Ask your AI anything...",accept_file="multiple",accept_audio =True):
    
    user_text = prompt.text
    
    # Display and save user message
    with st.chat_message("user"):
        st.markdown(user_text)
    st.session_state.messages.append({"role": "user", "content": user_text})

    # Generate and display AI response
    with st.chat_message("assistant"):
        ai_response = ai_model(user_text)
        st.markdown(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})
    
    # saving chats data in json format
    with open(chat_file_path, 'wb',encoding="utf-8") as f :
        json.dump(st.session_state.messages, f, indent= 4)
    
    


