import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

col1, col2 = st.columns(2)
with col1:
    chart_data = df[['Glucose', 'BloodPressure', 'BMI']].head(5)
    st.table(chart_data)
with col2:
    chart_data = df[['Glucose', 'BloodPressure', 'BMI']].head(20)
    st.area_chart(chart_data)
