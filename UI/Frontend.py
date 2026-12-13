import streamlit as st
from agents.model import ai_model

st.title("Wecome")
st.header("Enter your Quires")

input = st.chat_input(
    "enter your query",
    accept_audio= True ,
    accept_file= 'multiple'
)

ai_model(message = input)