import streamlit as st
import pandas as pd

players = pd.read_csv("playerStats.csv")

st.title("🏆 Ace Ranking")

numeric_cols = players.select_dtypes(
    include="number"
).columns

players["ACE_SCORE"] = (
    players[numeric_cols]
    .sum(axis=1)
)

ranking = players.sort_values(
    "ACE_SCORE",
    ascending=False
)

st.dataframe(
    ranking.head(20),
    use_container_width=True
)

st.bar_chart(
    ranking.head(10)
    .set_index(
        ranking.columns[0]
    )["ACE_SCORE"]
)