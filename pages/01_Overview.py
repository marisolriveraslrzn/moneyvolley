import streamlit as st
import pandas as pd
from utils import load_haikyuu_theme

st.set_page_config(page_title="Overview | MoneyVolley", page_icon="🏠", layout="wide")
load_haikyuu_theme()

players = pd.read_csv("playerStats.csv")
teams = pd.read_csv("teamStats.csv")
matches = pd.read_csv("matchStats.csv")

st.title("🏠 Tournament Overview")

col1, col2, col3 = st.columns(3)
col1.metric("🏐 Players", len(players))
col2.metric("🌎 Teams", len(teams))
col3.metric("🔥 Matches", len(matches))

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.subheader("Players Dataset")
    st.dataframe(players.head(), use_container_width=True)

with col2:
    st.subheader("Teams Dataset")
    st.dataframe(teams.head(), use_container_width=True)