import streamlit as st
import pandas as pd
import plotly.express as px

players = pd.read_csv("playerStats.csv")

st.title("🏐 Player Analysis")

numeric_cols = players.select_dtypes(
    include="number"
).columns

metric = st.selectbox(
    "Select Statistic",
    numeric_cols
)

fig = px.histogram(
    players,
    x=metric,
    color_discrete_sequence=["#F28C28"]
)

fig.update_layout(
    template="plotly_dark"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(players)