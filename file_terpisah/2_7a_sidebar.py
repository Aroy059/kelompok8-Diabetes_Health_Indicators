import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

# Menggunakan notasi objek
pilih = st.sidebar.selectbox("Pilih kolom yang ingin dilihat?", ("Glucose", "BMI", "Age"))
# Menggunakan notasi "with"
with st.sidebar:
    pilih_radio = st.radio("Pilih jenis tampilan", ("Tabel", "Grafik"))

st.write('Kolom:', pilih, '| Tampilan:', pilih_radio)
if pilih_radio == "Tabel":
    st.dataframe(df[[pilih]].head(20))
else:
    st.line_chart(df[pilih].head(50))
