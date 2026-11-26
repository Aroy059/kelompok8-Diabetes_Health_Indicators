import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

st.title('Belajar Membuat Tabel')
st.table(df.head(10))
