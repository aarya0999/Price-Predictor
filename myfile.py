import streamlit as st
import pickle

# Trained model ko load karo
model = pickle.load(open("model.pkl", "rb"))

# Function define karo
def run_app():
    st.title("Price Prediction App")

    # User input
    area = st.number_input("Enter Area (in Sqft):")

    # Predict button
    if st.button("Predict"):
        prediction = model.predict([[area]])
        st.success(f"Predicted Price: ₹{prediction[0]:,.2f}")

# Function call karo
run_app()
