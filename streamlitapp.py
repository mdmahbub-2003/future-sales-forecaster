import streamlit as st
import streamlit.components.v1 as components

# Remove Streamlit padding, header, footer
st.set_page_config(layout="wide")
st.markdown("""
    <style>
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}

        /* REMOVE CENTERING AND MAKE FULL-WIDTH */
        .block-container {
            padding-top: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }

        /* MAKE IFRAME FULL WIDTH */
        iframe {
            width: 100% !important;
        }
    </style>
""", unsafe_allow_html=True)

# Fullscreen React UI
components.iframe("http://127.0.0.1:8080", height=2000, scrolling=True)
