import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Smart Calculator",
    layout="wide"
)

# Load HTML
with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Load CSS
with open("style.css", "r", encoding="utf-8") as f:
    css = f"<style>{f.read()}</style>"

# Load JavaScript
with open("script.js", "r", encoding="utf-8") as f:
    js = f"<script>{f.read()}</script>"

# Render app
components.html(
    css + html + js,
    height=750,
    scrolling=False
)
