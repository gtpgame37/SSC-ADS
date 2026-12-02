"""About page: data source, how the tools work, limits and privacy, in plain language."""
import streamlit as st

from src.scoring import load_reference
from ui import card_head

# Optional: fill these in before deploying. Empty values are not shown.
GROUP_NAME = ""
REPO_URL = ""

try:
    n = load_reference()["n_respondents"]
except FileNotFoundError:
    n = 610

st.markdown(
    '<h1 class="ssc-h1">About</h1>'
    '<p class="ssc-lead">Background on this project, the survey behind it, and how to use it responsibly.</p>',
    unsafe_allow_html=True,
)

with st.container(key="card_about_what"):
    st.markdown(card_head("spa", "What is this?"), unsafe_allow_html=True)
    st.write(
        "Student Stress Check turns a published survey of university students into two simple "
        "tools: a **self-check for students** and an **insights page for guidance counselors**. "
        "It was built as an applied data science group project."
    )
    st.markdown(
        "- **Self-Check** (home page): answer 15 short statements and see how your "
        "answers compare with surveyed students.\n"
        "- **Campus Insights:** see how stress differs between groups of students, for example by "
        "gender, age group or stage of study."
    )

with st.container(key="card_about_data"):
    st.markdown(card_head("dataset", "Where does the data come from?"), unsafe_allow_html=True)
    st.write(
        f"{n} university students took part in a survey at the University of Anbar, Iraq. They "
        "rated 15 statements from *Never* to *Always* and shared their gender, age, marital status "
        "and stage of study."
    )
    st.markdown(
        "**Source:** Hussen, F. M., Ibrahim, H. M., & Nafea, A. A. (2026). *Student Psychological "
        "Stress Survey Dataset (University of Anbar, Iraq)*, Version 2. Mendeley Data. "
        "[https://doi.org/10.17632/428whwsk6c.2](https://doi.org/10.17632/428whwsk6c.2)"
    )
    st.caption("The dataset is used under its published licence. See the dataset page for the terms.")

with st.container(key="card_about_how"):
    st.markdown(card_head("calculate", "How does the Student Stress Check work?"), unsafe_allow_html=True)
    st.markdown(
        "1. You answer 15 statements.\n"
        "2. The statements are grouped into four areas: **Exams & sleep**, **Studying**, "
        "**Money** and **Friends & campus life**. The grouping comes from how students' answers "
        "moved together in the survey. Your score in an area is the average of its statements.\n"
        "3. Your answers are compared with the average answers of three groups of surveyed "
        "students (Lower, Moderate and Higher stress), and you are matched to the closest one.\n"
        "4. For each area we show where your score sits among surveyed students, for example "
        "\"higher than about 80% of surveyed students\"."
    )
    st.write(
        "The three groups come from the survey authors' clustering of similar answers. In our own "
        "checks they were not sharply separated, so think of them as convenient segments of a "
        "continuum, not distinct types of people."
    )

with st.container(key="card_about_limits"):
    st.markdown(card_head("info", "What it cannot do", warm=True), unsafe_allow_html=True)
    st.markdown(
        "- It is **not a diagnosis** and cannot tell you whether you need help.\n"
        "- It does **not predict** how you will feel or perform in the future.\n"
        "- It compares you with students from **one university**. Students at other schools or in "
        "other countries may answer differently.\n"
        "- Answers in the survey were **self-reported**.\n"
        "- It should **not be used to label or judge** any student."
    )

with st.container(key="card_about_privacy"):
    st.markdown(card_head("verified_user", "Your privacy"), unsafe_allow_html=True)
    st.markdown(
        "- Your answers are used only while you are on the page. This app does **not store** them.\n"
        "- There is no login, and nothing you enter is uploaded or shared.\n"
        "- The service that hosts the app may record ordinary technical information, such as "
        "page visits."
    )

with st.container(key="card_about_support"):
    st.markdown(card_head("support_agent", "If you need support"), unsafe_allow_html=True)
    st.markdown(
        "- Talk with a guidance counselor or your campus support services.\n"
        "- Share how you feel with someone you trust, such as a friend, family member or teacher.\n"
        "- If you ever feel unsafe or think about harming yourself, contact your local emergency "
        "number or a crisis line right away."
    )

with st.container(key="card_about_project"):
    st.markdown(card_head("groups", "About the project"), unsafe_allow_html=True)
    st.write("Built as an applied data science group project using Python and Streamlit.")
    if GROUP_NAME:
        st.write(f"**Group:** {GROUP_NAME}")
    if REPO_URL:
        st.markdown(f"**Source code:** [{REPO_URL}]({REPO_URL})")
