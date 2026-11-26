import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

st.write(len(df))
st.write(df.head())
