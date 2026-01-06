import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="AI ML Engineers Management System",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default UI
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Load your HTML file
html = Path("index.html").read_text(encoding="utf-8")

# Render HTML
st.components.v1.html(
    html,
    height=2500,
    scrolling=True
)
