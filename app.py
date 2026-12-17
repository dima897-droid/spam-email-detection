import streamlit as st
from model.predict import inference

# Page title and short description
st.title("Spam Email Detector")
st.write("Write or paste an email, then press Predict.")

# Input box for the email text
email = st.text_area("Email text", height=200)

# Run the prediction when the button is pressed
if st.button("Predict"):
    if email.strip() == "":
        st.warning("Please enter some text first.")
    else:
        label, confidence = inference(email)
        if label == "Spam":
            st.error(f"Result: {label}")
        else:
            st.success(f"Result: {label}")
        st.write(f"Confidence: {confidence:.2%}")