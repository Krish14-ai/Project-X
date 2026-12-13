import streamlit as st


st.title("Wecome")
st.header("Enter your Quires")

text = st.text_input("enter your query")

choice = st.selectbox(
        label = "select your desired input type",
        options= ['text', 'documents', 'images','audio']
)

if choice is 'text' : 
    st.text('hi')
if st.button("enter"):
    st.success('done')
