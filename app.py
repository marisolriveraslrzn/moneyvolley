import streamlit as st

st.set_page_config(
    page_title="MoneyVolley",
    page_icon="🏐",
    layout="wide"
)

with open(".streamlit/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
# 🏐 MONEYVOLLEY

### Discover Hidden Volleyball Talent Through Data

🔥 Inspired by competitive anime sports

⚡ Analytics inspired by Moneyball

🏆 VNL 2025 Men's Edition
""")

st.divider()

st.image(
    "https://images.unsplash.com/photo-1612872087720-bb876e2e67d1",
    use_container_width=True
)

st.info(
    "Use the navigation menu on the left to explore players, teams and hidden gems."
)