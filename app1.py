import streamlit as st

st.title(" SIMPLE INPUT APP")

name=st.text_input("Enter Your Name")

if st.button ("submit"):
    st.write("hello ", name )