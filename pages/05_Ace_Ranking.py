import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_haikyuu_theme, style_plotly_glass

st.set_page_config(page_title="Ace Ranking | MoneyVolley", page_icon="🏆", layout="wide")
load_haikyuu_theme()

players = pd.read_csv("playerStats.csv")

st.title("🏆 Ace Ranking")

numeric_cols = players.select_dtypes(include="number").columns
players["ACE_SCORE"] = players[numeric_cols].sum(axis=1)

ranking = players.sort_values("ACE_SCORE", ascending=False)

st.dataframe(ranking.head(20), use_container_width=True)

top10 = ranking.head(10).sort_values("ACE_SCORE", ascending=True)
fig = px.bar(
    top10,
    x="ACE_SCORE",
    y=top10.columns[0],
    orientation="h",
    color="ACE_SCORE",
    color_continuous_scale=["#F7C582", "#FF6B00", "#C94A4A"],
    title="Top 10 Aces"
)
fig = style_plotly_glass(fig, height=450)
st.plotly_chart(fig, use_container_width=True)