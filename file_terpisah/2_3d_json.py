import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

st.json({
    'Nama Dataset': 'Data Diabetes',
    'Jumlah Baris': int(df.shape[0]),
    'Jumlah Kolom': int(df.shape[1]),
    'Atribut': list(df.columns),
    'Target': 'Outcome (0 = tidak diabetes, 1 = diabetes)',
})
