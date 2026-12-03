import streamlit as st
import pandas as pd
import plotly.express as px

matches = pd.read_csv("matchStats.csv")

st.title("🔥 Match Analysis")

st.dataframe(matches.head())

numeric_cols = matches.select_dtypes(
    include="number"
).columns

if len(numeric_cols):

    metric = st.selectbox(
        "Select Match Metric",
        numeric_cols
    )

    fig = px.box(
        matches,
        y=metric,
        color_discrete_sequence=["#F28C28"]
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )