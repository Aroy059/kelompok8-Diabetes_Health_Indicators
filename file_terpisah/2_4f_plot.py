import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

import plotly.express as px

data = df.copy()
data['Outcome'] = data['Outcome'].astype(str)
fig = px.scatter(data, x="Glucose", y="BMI", size="Age",
                 color="Outcome", hover_name="Id", size_max=30)
tab1, tab2 = st.tabs(["Streamlit theme (default)", "Plotly native theme"])
with tab1:
    st.plotly_chart(fig, theme="streamlit", width="stretch")
with tab2:
    st.plotly_chart(fig, theme=None, width="stretch")
