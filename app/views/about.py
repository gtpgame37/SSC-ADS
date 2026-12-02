"""About page: data source, how the tools work, limits and privacy, in plain language."""
import streamlit as st

from src.scoring import load_reference
from ui import esc, icon

GROUP_NAME = "Ground Truth Projections"
REPO_URL = "https://github.com/gtpgame37/SSC-ADS"

try:
    n = load_reference()["n_respondents"]
except FileNotFoundError:
    n = 610

st.markdown(
    '<h1 class="ssc-h1">About Student Stress Check</h1>'
    '<p class="ssc-lead">Background on this project, the survey behind it, and how to use it '
    "responsibly.</p>",
    unsafe_allow_html=True,
)

cards = [
    (
        "spa",
        "What is this?",
        "<p>Student Stress Check turns a published survey of university students into two simple "
        "tools: a <strong>self-check for students</strong> and an <strong>insights page for "
        "guidance counselors</strong>.</p>"
        "<ul><li><strong>Self-Check:</strong> answer 15 short statements and compare your scores "
        "with surveyed students.</li>"
        "<li><strong>Campus Insights:</strong> explore stress patterns across student groups such "
        "as gender, age group, and stage of study.</li></ul>",
    ),
    (
        "dataset",
        "Where does the data come from?",
        f"<p>{n} university students took part in a survey at the University of Anbar, Iraq, "
        "rating 15 statements from <em>Never</em> to <em>Always</em> alongside demographic details.</p>"
        "<p><strong>Source:</strong> Hussen, F. M., Ibrahim, H. M., &amp; Nafea, A. A. (2026). "
        "<em>Student Psychological Stress Survey Dataset (University of Anbar, Iraq)</em>, Version 2. "
        "Mendeley Data. DOI: <code>10.17632/428whwsk6c.2</code>.</p>",
    ),
    (
        "calculate",
        "How does the Student Stress Check work?",
        "<p>Survey responses are summarized into three stress profiles (<strong>Lower</strong>, "
        "<strong>Moderate</strong>, and <strong>Higher</strong>) and four everyday domains "
        "(<strong>Exams &amp; sleep</strong>, <strong>Studying</strong>, <strong>Money</strong>, and "
        "<strong>Friends &amp; campus life</strong>). Your 15 answers are matched to the closest "
        "profile using Euclidean distance, and each domain shows your percentile standing against "
        "the surveyed cohort.</p>",
    ),
    (
        "info",
        "What it cannot do",
        "<ul><li>Not a medical, clinical, or psychological diagnosis.</li>"
        "<li>Does not predict future mental health or academic outcomes.</li>"
        "<li>Reflects one university sample and should not label or judge any student.</li></ul>",
    ),
    (
        "verified_user",
        "Your privacy &amp; support",
        "<p>Your check-in answers stay in your active session and are not stored or logged. "
        "If campus pressure feels heavy, reach out to your campus guidance office, a trusted "
        "mentor, or a local support helpline.</p>"
        f"<p><strong>Team:</strong> {esc(GROUP_NAME)} · "
        f'<a href="{esc(REPO_URL)}" target="_blank">GitHub Repository</a></p>',
    ),
]

for icon_name, title_txt, body_html in cards:
    st.markdown(
        '<div style="background:#FFFFFF;border-radius:20px;padding:24px;box-shadow:0 2px 12px rgba(22,29,26,0.04);margin-top:16px;">'
        '<div class="ssc-card-head" style="margin-bottom:8px;">'
        f'<span class="ssc-icon-circle">{icon(icon_name)}</span>'
        f'<h2 class="ssc-headline-md">{esc(title_txt)}</h2></div>'
        f'<div class="ssc-sub" style="color:#414944;">{body_html}</div></div>',
        unsafe_allow_html=True,
    )
