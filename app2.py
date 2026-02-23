import streamlit as st

st.title("WELCOME TO BASIC STREAMLIT ")
age=st.slider("Enter Age" , 1 , 100)
city=st.selectbox("Select City", [ 'maharashtra' , 'goa' , 'delhi' , 'mumbai'])

if st.button("submit"):
    st.write("Age:",age)
    st.write("City:",city)