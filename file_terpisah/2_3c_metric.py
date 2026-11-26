import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

g1 = df[df['Outcome'] == 1]['Glucose'].mean()
g0 = df[df['Outcome'] == 0]['Glucose'].mean()
st.metric(label="Rata-rata Glucose (Diabetes)", value=f"{g1:.1f}", delta=f"{g1-g0:.1f} dari non-diabetes")
st.caption('Di bawah ini kombinasi st.metric() dengan st.columns()')
st.divider()
kolom1, kolom2, kolom3 = st.columns(3)
kolom1.metric("Rata-rata BMI", f"{df['BMI'].mean():.1f}")
kolom2.metric("Rata-rata Usia", f"{df['Age'].mean():.1f} th")
kolom3.metric("Persentase Diabetes", f"{df['Outcome'].mean()*100:.0f}%")
