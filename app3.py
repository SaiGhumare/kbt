import streamlit as st 
st.title("SIMPLE  CALCULATOR ")

num =st.number_input("Enter Your 1st Number", step=1)

num1 =st.number_input("Enter Your 2nd Number", step=1)

operation =st.selectbox("Select your Operation", ['ADD', 'SUB', 'MULTI', 'DIV'])

if st.button("Calculate"):
    if operation == "ADD":
      st.write(int(num+num1))
    elif operation == "SUB":
      st.write(int(num-num1))

    elif operation == "MULTI":
       st.write(int(num*num1))
    
    elif operation == "DIV":
       st.write(int(num/num1))

    else: 
       st.write("Cannot divide by Zero")
