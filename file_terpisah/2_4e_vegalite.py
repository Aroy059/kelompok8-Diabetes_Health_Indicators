import streamlit as st
import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")

source = df
chart = {
    "mark": "point",
    "encoding": {
        "x": {"field": "Glucose", "type": "quantitative"},
        "y": {"field": "BMI", "type": "quantitative"},
        "color": {"field": "Outcome", "type": "nominal"},
        "shape": {"field": "Outcome", "type": "nominal"},
    },
}
tab1, tab2 = st.tabs(["Streamlit theme (default)", "Vega-Lite native theme"])
with tab1:
    st.vega_lite_chart(source, chart, theme="streamlit", width="stretch")
with tab2:
    st.vega_lite_chart(source, chart, theme=None, width="stretch")
