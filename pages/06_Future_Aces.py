import streamlit as st
import pandas as pd
import plotly.express as px

players = pd.read_csv("playerStats.csv")

st.title("💎 Future Aces")

numeric_cols = players.select_dtypes(
    include="number"
).columns

x_metric = st.selectbox(
    "X Axis",
    numeric_cols,
    index=0
)

y_metric = st.selectbox(
    "Y Axis",
    numeric_cols,
    index=1
)

fig = px.scatter(
    players,
    x=x_metric,
    y=y_metric,
    size=numeric_cols[0],
    color=numeric_cols[1],
    color_continuous_scale="oranges",
    hover_data=players.columns
)

fig.update_layout(
    template="plotly_dark",
    height=700
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.success(
    "Players in the upper-right corner may represent future superstar talents."
)