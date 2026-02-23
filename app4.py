import streamlit as  st

st.title(" CHATBOT")

Q=st.text_input("Ask AnyThing")

send = st.text_input("")

if st.button(send):
    st.write("Java is interpreter lang",Q)