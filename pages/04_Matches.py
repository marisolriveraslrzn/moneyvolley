import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_haikyuu_theme, style_plotly_glass

st.set_page_config(page_title="Matches | MoneyVolley", page_icon="🔥", layout="wide")
load_haikyuu_theme()

matches = pd.read_csv("matchStats.csv")

st.title("🔥 Match Analysis")
st.dataframe(matches.head(), use_container_width=True)

numeric_cols = matches.select_dtypes(include="number").columns

if len(numeric_cols):
    metric = st.selectbox("Select Match Metric", numeric_cols)
    fig = px.box(
        matches,
        y=metric,
        color_discrete_sequence=["#FF6B00"]
    )
    fig = style_plotly_glass(fig)
    st.plotly_chart(fig, use_container_width=True)