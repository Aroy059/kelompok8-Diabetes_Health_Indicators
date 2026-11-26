import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

chart_data = df[['Glucose', 'BloodPressure', 'BMI']].head(20)
st.table(chart_data.head(5))
st.area_chart(chart_data)
