import streamlit as st

# Custom CSS
st.markdown("""
<style>

 
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #74ebd5, #ACB6E5);
}

 
h1 {
    text-align: center;
    color: darkblue;
}

 
label {
    font-weight: bold;
    color: #333333;
}

 
.stButton > button {
    background-color: green;
    color: white;
    border-radius: 25px;
    height: 50px;
    width: 150px;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

 
.stButton > button:hover {
    background-color: darkgreen;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.title("WELCOME TO BASIC STREAMLIT")

age = st.slider("Enter Age", 1, 100)
city = st.selectbox("Select City", ['maharashtra', 'goa', 'delhi', 'mumbai'])

if st.button("Submit"):
    st.success("Form Submitted Successfully!")
    st.write("Age:", age)
    st.write("City:", city)