import streamlit as st

code = '''import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")
print(df.shape)'''
st.code(code, language='python')
st.code('jumlah_data = 200')
