import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

tab1, tab2 = st.tabs(["📈 Chart", "🗃 Data"])
data = df['Glucose'].head(30)
tab1.subheader("contoh tab dengan grafik")
tab1.line_chart(data)
tab2.subheader("contoh tab dengan data")
tab2.write(data)
