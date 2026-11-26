import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

st.title('Belajar DataFrame')
st.dataframe(df)
