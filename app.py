import streamlit as st
import pandas as pd
from joblib import load

st.set_page_config(page_title="Milk Quality Prediction", page_icon=":milk_glass:", layout="wide")
st.title('Milk Quality Prediction App')
st.markdown("""
This app predicts the quality grade of milk 
based on physicochemical and sensory measurements using a trained model.
""")
st.sidebar.header('Input Features')

# Load the trained model pipeline
model = load("./Milk_Quality_Model.joblib")

# Collect milk quality features from the user (based on your dataset stats)
pH = st.number_input('pH', min_value=3.0, max_value=9.5, value=6.7, step=0.1)
temprature = st.number_input('Temprature', min_value=34, max_value=90, value=41, step=1)
taste = st.selectbox('Taste', [0, 1], index=1)       # 0: Bad, 1: Good
odor = st.selectbox('Odor', [0, 1], index=1)         # 0: Bad, 1: Good
fat = st.selectbox('Fat', [0, 1], index=1)           # 0: Low, 1: High
turbidity = st.selectbox('Turbidity', [0, 1], index=0)  # 0: Clear, 1: Cloudy
colour = st.number_input('Colour', min_value=240, max_value=255, value=255, step=1)

predict = st.button('Predict Milk Quality')

if predict:
    input_data = pd.DataFrame([{
        'pH': pH,
        'Temprature': temprature,
        'Taste': taste,
        'Odor': odor,
        'Fat': fat,
        'Turbidity': turbidity,
        'Colour': colour
    }])
    prediction = model.predict(input_data)[0]
    # Use the correct mapping from your encoder
    grade_map = {0: "High", 1: "Low", 2: "Medium"}
    grade_label = grade_map.get(prediction, "Unknown")
    if grade_label == "High":
        st.success(f"Predicted Milk Quality Grade: {grade_label}")
    elif grade_label == "Medium":
        st.info(f"Predicted Milk Quality Grade: {grade_label}")
    elif grade_label == "Low":
        st.warning(f"Predicted Milk Quality Grade: {grade_label}")
    else:
        st.error("Prediction error: Unknown grade result")
