import streamlit as st

import google.genai as genai

Api_key = st.secrets["GOOGLE_API_KEY"]

CLIENT = genai.Client(api_key= Api_key )

st.title("BMI Prediction App")

wt = st.number_input("Enter your weight in kg", min_value=1.0, max_value=300.0, value=70.0)
ht = st.number_input("Enter your height m", min_value=0.5, max_value=2.5, value=1.7)

bmi = wt / (ht ** 2)
st.write(f"Your BMI is: {bmi:.2f}")

prompt = f"Act like a medical professional and provide a detailed analysis of the BMI value {bmi:.2f}. Include information about the health implications, potential risks, and recommendations for maintaining or improving health based on this BMI."

if st.button(" analyze the BMI with AI"):
    st.write("Analyzing BMI with AI...")
    response = client.models.generate_content(
        model="gemini.3.5-flash",)
    content = genai.Content(prompt=prompt)
    
    
    st.write(response.output_text)