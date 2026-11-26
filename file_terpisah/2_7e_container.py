import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

# cara pertama menggunakan with
with st.container():
    st.write("ini didalam container")
st.write("ini diluar container")
# cara kedua menggunakan objek
klik = st.container()
klik.write('ini adalah contoh container')
klik.bar_chart(df['Outcome'].value_counts())
