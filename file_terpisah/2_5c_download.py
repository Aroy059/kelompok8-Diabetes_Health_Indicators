import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

@st.cache_data
def convert_df(data):
    # mengubah dataframe menjadi csv
    return data.to_csv(index=False, sep=";").encode('utf-8')

csv = convert_df(df)
st.download_button(
    label="Download data",
    data=csv,
    file_name='data.csv',
    mime='text/csv',
)
