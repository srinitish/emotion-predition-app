import streamlit as st
import joblib

model = joblib.load("model.plk")  

st.title("Emotion Prediction App")
st.write("Enter your thought/sentence below and get the predicted emotion.")


user_input = st.text_area("Write your thought here:", height=150)


if st.button("Predict Emotion"):
    if user_input.strip() == "":
        st.warning("Please enter a thought to analyze.")
    else:

        prediction = model.predict([user_input])[0]
        if(prediction ==0):
            st.success(f"Predicted Emotion: Anger 😡")
        elif(prediction == 1):
            st.success(f"Predicted Emotion: Fear 😨")
        else:
            st.success(f"Predicted Emotion: Joy 🤗")

        