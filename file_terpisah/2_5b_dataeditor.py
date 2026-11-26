import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

tampil = st.data_editor(df.head(10), num_rows="dynamic", width="stretch")
