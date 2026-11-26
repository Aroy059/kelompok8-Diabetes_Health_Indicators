import streamlit as st
import pandas as pd

upload = st.file_uploader("Choose a CSV file", type="csv", accept_multiple_files=True)
st.write('file yang diupload', upload)
for f in upload:
    st.write(f.name)
    st.dataframe(pd.read_csv(f, sep=";"))
