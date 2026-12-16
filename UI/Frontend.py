import streamlit as st
from agents.model import ai_model

st.title("Wecome")
st.header("Your Personilized AI assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"],):
        st.markdown(message["content"])

# Chat Directory path 
chat_data_path = r'C:\Users\Krish\Downloads\Project-X\Chat_Data'

# Capture new user input
if prompt := st.chat_input("Ask your AI anything...",accept_file="multiple",accept_audio =True):
    
    # Display and save user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate and display AI response
    with st.chat_message("assistant"):
        ai_response = ai_model(prompt)
        st.markdown(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})
    
    # saving chats data
    with open(chat_data_path, 'wb') as f :
        f.write(f'user : {prompt}')
    
    


