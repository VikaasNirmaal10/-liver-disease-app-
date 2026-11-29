import joblib
import pandas as pd
import streamlit as st

model = joblib.load('liver_model.joblib')

st.title('Liver Disease Prediction')
st.warning('For learning only. Not for medical diagnosis.')

age = st.number_input('Age', 1, 90, 45)
gender = st.selectbox('Gender', ['Male', 'Female'])

fields = {
    'Total_Bilirubin': 1.8, 'Direct_Bilirubin': 0.8,
    'Alkaline_Phosphotase': 290.0, 'ALT_SGPT': 60.0, 'AST_SGOT': 75.0,
    'Total_Proteins': 6.5, 'Albumin': 3.1, 'AG_Ratio': 0.9,
}
values = {name: st.number_input(name, min_value=0.0, value=default)
          for name, default in fields.items()}

if st.button('Predict'):
    row = pd.DataFrame([{'Age': age, 'Gender': 1 if gender == 'Male' else 0, **values}])
    if model.predict(row)[0] == 1:
        st.error('Model prediction: liver disease likely')
    else:
        st.success('Model prediction: liver disease not indicated')