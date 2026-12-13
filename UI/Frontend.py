import streamlit as st


st.title("Wecome")
st.header("Enter your Quires")

text = st.text_input("enter your query")

if st.button("enter"):
    st.success('done')
