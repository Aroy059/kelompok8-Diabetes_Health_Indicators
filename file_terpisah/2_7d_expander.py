import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

# cara pertama menggunakan with
with st.expander("Klik untuk melihat Expander"):
    st.write('ini adalah contoh expander')
    st.bar_chart(df['Outcome'].value_counts())
# cara kedua menggunakan objek
klik = st.expander("Klik untuk melihat Expander 2")
klik.write('ini adalah contoh expander')
klik.bar_chart(df['Outcome'].value_counts())
