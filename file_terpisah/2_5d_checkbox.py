import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

if st.checkbox('Tampilkan dataset'):
    st.dataframe(df)
pilih = st.radio("Pilih kelompok", ('Semua', 'Diabetes (1)', 'Tidak diabetes (0)'))
st.write('Pilihan:', pilih)
kolom = st.selectbox("Menu kolom", ('Glucose', 'BMI', 'Age'))
st.write('Rata-rata', kolom, '=', round(df[kolom].mean(), 2))
