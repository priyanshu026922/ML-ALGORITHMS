import streamlit as st

st.title("streamLIT")
name=st.text_input("enter your name")


age=st.slider("select thge age:",0,100,25)

st.write(f"age is{age}")
if name:
    st.write(f"hello {name}")
     


option =[]