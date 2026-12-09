from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Avero Chair Catalogue",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_file = Path(__file__).parent / "chair-catalogue.html"

if not html_file.exists():
    st.error(
        "Original catalogue not found. "
        "Please add chair-catalogue.html "
        "to the repository root."
    )
else:
    html = html_file.read_text(encoding="utf-8")
    components.html(
        html,
        height=1000,
        scrolling=True,
    )
  
