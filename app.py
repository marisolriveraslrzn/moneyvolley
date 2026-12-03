import streamlit as st
from utils import load_haikyuu_theme

st.set_page_config(
    page_title="MoneyVolley | VNL Analytics",
    page_icon="🏐",
    layout="wide"
)

load_haikyuu_theme()

st.markdown("""
<div class="hero-banner">
<h1>🏐 MONEYVOLLEY</h1>
<div class="hero-subtitle">FLY HIGH • DISCOVER HIDDEN VOLLEYBALL TALENT THROUGH DATA</div>
<div class="badge-row">
<span class="haikyuu-badge">🔥 Karasuno Spirit</span>
<span class="haikyuu-badge">⚡ Moneyball Scouting</span>
<span class="haikyuu-badge">🏆 VNL 2025 Men's Edition</span>
</div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image(
        "https://images.unsplash.com/photo-1612872087720-bb876e2e67d1",
        use_container_width=True
    )

st.info("👈 **Scouting Menu:** Usa la barra lateral izquierda para analizar jugadores, equipos y descubrir a los próximos *Little Giants*.")