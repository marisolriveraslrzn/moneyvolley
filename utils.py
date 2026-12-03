import streamlit as st

def load_haikyuu_theme():
    with open(".streamlit/style.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def style_plotly_glass(fig, height=520):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(22, 27, 40, 0.55)", # Efecto cristal translúcido
        plot_bgcolor="rgba(14, 19, 31, 0.45)",
        font=dict(family="Inter, sans-serif", color="#F4F4F6"),
        title_font=dict(family="Oswald, sans-serif", size=22, color="#FF6B00"),
        height=height,
        margin=dict(l=30, r=30, t=50, b=30),
        xaxis=dict(gridcolor="rgba(255, 255, 255, 0.06)", zerolinecolor="rgba(255, 255, 255, 0.1)"),
        yaxis=dict(gridcolor="rgba(255, 255, 255, 0.06)", zerolinecolor="rgba(255, 255, 255, 0.1)"),
    )
    return fig