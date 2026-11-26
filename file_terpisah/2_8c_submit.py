import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

st.title("Aplikasi Dasar Streamlit Formulir")
with st.form("Formulir Data Pasien"):
    col1, col2 = st.columns(2)
    with col1:
        nama = st.text_input("Nama")
        umur = st.number_input("Umur", min_value=0, max_value=100, step=1)
        alamat = st.text_area("Alamat")
        riwayat = st.selectbox("Riwayat keluarga diabetes", ["Tidak ada", "Ada"])
    with col2:
        keluhan = st.multiselect("Keluhan", ["Sering haus", "Sering lelah", "Berat badan turun"])
        glucose = st.number_input("Glucose", min_value=0, max_value=200, step=1)
        tekanan = st.number_input("BloodPressure", min_value=0, max_value=130, step=1)
        bmi = st.number_input("BMI", min_value=0.0, max_value=60.0, step=0.1)
    submit_button = st.form_submit_button(label="Submit")

if submit_button:
    st.write("Data Pasien:")
    st.write("Nama:", nama)
    st.write("Umur:", umur)
    st.write("Alamat:", alamat)
    st.write("Riwayat:", riwayat)
    st.write("Keluhan:", keluhan)
    st.write("Rata-rata (Glucose, BloodPressure, BMI) pasien:", round((glucose + tekanan + bmi) / 3, 2))
    st.write("Rata-rata Glucose pada dataset:", round(df['Glucose'].mean(), 2))
