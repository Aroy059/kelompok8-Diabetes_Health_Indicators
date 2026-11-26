import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

usia = st.slider('Berapa Usia Pasien?', int(df['Age'].min()), int(df['Age'].max()), 30)
st.write('Usia dipilih', usia, 'tahun; jumlah pasien di atas usia ini:', int((df['Age'] > usia).sum()))
nilai = st.slider('Pilih Interval DiabetesPedigreeFunction', min_value=0.0, max_value=2.0, step=0.1, value=0.5)
st.write('Nilai Interval yang dipilih adalah :', nilai)
