import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

import altair as alt

c = alt.Chart(df).mark_circle().encode(
    x='Glucose', y='BMI', size='Age', color='Outcome:N',
    tooltip=['Glucose', 'BMI', 'Age', 'Outcome'])
st.altair_chart(c, width="stretch")
