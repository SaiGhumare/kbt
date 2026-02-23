import streamlit as st

st.set_page_config(page_title="Styled Form", page_icon="📝", layout="centered")

# --------- CSS ---------
st.markdown("""
<style>

/* Main Background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #667eea, #764ba2);
}

/* Center Card */
.form-container {
    background-color: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.2);
}

/* Title */
h1 {
    text-align: center;
    color: white;
}

/* Button Styling */
.stButton > button {
    background-color: #4CAF50;
    color: white;
    border-radius: 25px;
    height: 45px;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #45a049;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.title("📋 Student Registration Form")

# Form Card Container
st.markdown('<div class="form-container">', unsafe_allow_html=True)

with st.form("student_form"):
    
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=1, max_value=100, step=1, format="%d")
    email = st.text_input("Email")
    gender = st.radio("Gender", ["Male", "Female", "Other"])
    course = st.selectbox("Course", 
                          ["Python", "Django", "Data Science", "Machine Learning"])
    agree = st.checkbox("I agree to terms and conditions")

    submit = st.form_submit_button("Register")

st.markdown('</div>', unsafe_allow_html=True)

# After Submit
if submit:
    if name and email and agree:
        st.success("Registration Successful ✅")
        st.write("### Submitted Details:")
        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Email:", email)
        st.write("Gender:", gender)
        st.write("Course:", course)
    else:
        st.error("Please fill all required fields and accept terms.")