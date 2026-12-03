import streamlit as st
import pandas as pd
import plotly.express as px

teams = pd.read_csv("teamStats.csv")

st.title("🌎 Team Analysis")

numeric_cols = teams.select_dtypes(
    include="number"
).columns

selected = st.selectbox(
    "Team Metric",
    numeric_cols
)

team_column = teams.columns[0]

fig = px.bar(
    teams.sort_values(
        selected,
        ascending=False
    ),
    x=team_column,
    y=selected,
    color=selected,
    color_continuous_scale="oranges"
)

fig.update_layout(
    template="plotly_dark"
)

st.plotly_chart(
    fig,
    use_container_width=True
)