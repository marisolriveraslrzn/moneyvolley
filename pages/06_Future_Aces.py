import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_haikyuu_theme, style_plotly_glass

st.set_page_config(page_title="Future Aces | MoneyVolley", page_icon="💎", layout="wide")
load_haikyuu_theme()

players = pd.read_csv("playerStats.csv")

st.title("💎 Future Aces")

numeric_cols = players.select_dtypes(include="number").columns

col1, col2 = st.columns(2)
with col1:
    x_metric = st.selectbox("X Axis", numeric_cols, index=0)
with col2:
    y_metric = st.selectbox("Y Axis", numeric_cols, index=1)

fig = px.scatter(
    players,
    x=x_metric,
    y=y_metric,
    size=numeric_cols[0],
    color=numeric_cols[1],
    color_continuous_scale=["#F7C582", "#FF6B00", "#C94A4A"],
    hover_name=players.columns[0],
    hover_data=players.columns
)

# Cuadrantes promedio estilo scouting
fig.add_vline(x=players[x_metric].mean(), line_dash="dash", line_color="#F7C582", opacity=0.45)
fig.add_hline(y=players[y_metric].mean(), line_dash="dash", line_color="#F7C582", opacity=0.45)

fig = style_plotly_glass(fig, height=680)
st.plotly_chart(fig, use_container_width=True)

st.success("👑 Players in the upper-right corner may represent future superstar talents.")