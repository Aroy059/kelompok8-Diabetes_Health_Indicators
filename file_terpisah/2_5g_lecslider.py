import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

opsi = ['Glucose', 'BloodPressure', 'BMI']
pilih = st.select_slider('Kolom yang dianalisis', options=opsi)
st.write('pilihan kamu', pilih, '| rata-rata:', round(df[pilih].mean(), 2))
rentang = range(0, 9)
pilihan = st.select_slider('Jumlah Kehamilan (Pregnancies)', options=rentang, value=2)
st.write('pilihan kamu', pilihan, '| jumlah pasien:', int((df['Pregnancies'] == pilihan).sum()))
