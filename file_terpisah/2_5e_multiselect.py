import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

options = st.multiselect('Kolom yang ditampilkan?', list(df.columns), default=['Glucose', 'BMI'])
st.write('Kamu Memilih:', options)
if options:
    st.dataframe(df[options])
