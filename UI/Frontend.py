import streamlit as st
from agents.model import ai_model

st.title("Wecome")
st.header("Enter your Quires")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"],):
        st.markdown(message["content"])

# 3. Capture new user input
if prompt := st.chat_input(
            "Ask your AI something...",
            accept_file="multiple",
            accept_audio =True):
    
    # Display and save user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate and display AI response
    with st.chat_message("assistant"):
        ai_response = ai_model(prompt)
        st.markdown(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})
    


