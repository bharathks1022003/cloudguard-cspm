from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CloudGuard CSPM — Enterprise Cloud Security Operations Console",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove default Streamlit padding, header, and footer for a full-bleed SaaS console
st.markdown(
    """
    <style>
        #MainMenu, header, footer { visibility: hidden; }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            display: block;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_file = Path(__file__).parent / "index.html"
html_content = html_file.read_text(encoding="utf-8")

components.html(html_content, height=960, scrolling=True)