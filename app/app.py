"""Student Stress Check: entry point. Sets up the look, the top navigation bar and the page router.

Run from the project root:  streamlit run app/app.py
"""
import sys

from pathlib import Path

import streamlit as st

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))  # project root, for `src`
sys.path.append(str(HERE))         # app folder, for `ui`

st.set_page_config(
    page_title="Student Stress Check", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed"
)

from ui import inject_css, render_particles, render_topnav  # noqa: E402

inject_css()
render_particles()

pages = [
    st.Page("views/self_check.py", title="Self-Check", default=True),
    st.Page("views/insights.py", title="Campus Insights"),
    st.Page("views/about.py", title="About"),
]
# The built-in navigation is hidden: render_topnav() draws the frosted top bar instead.
navigation = st.navigation(pages, position="hidden")
render_topnav(pages, navigation)

navigation.run()
