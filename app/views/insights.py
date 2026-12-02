"""Campus Insights: plain-language view of how stress differs between groups of students.
Built for guidance counselors and student affairs staff.
"""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.insights import load_insights
from ui import card_head, esc

AREA_NAMES = {
    "exam_sleep": "Exams & sleep",
    "study_difficulty": "Studying",
    "financial": "Money",
    "social": "Friends & campus life",
}
# (bar colour, text colour) per stress group, shared by the HTML bar and the charts
GROUP_STYLE = {
    "Lower": ("#B5E2C9", "#254E3B"),
    "Moderate": ("#CCE5FF", "#0C334D"),
    "Higher": ("#FFDBD0", "#772F18"),
}
GROUP_NOTES = {
    "Lower": "low stress in all four areas",
    "Moderate": "stress mostly about exams, sleep and studying; much less about money or social life",
    "Higher": "stress across studying, money and social life, not only exams",
}
COLOR_A, COLOR_B = "#254E3B", "#97472E"  # forest green and terracotta, as in the design reference
SCALE_LABELS = ["Never", "Rarely", "Sometimes", "Often", "Always"]


@st.cache_data
def get_insights() -> dict:
    return load_insights()


def style_fig(fig: go.Figure) -> go.Figure:
    """Transparent background and the app's typeface, so charts sit naturally on the cards."""
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#414944", size=13),
    )
    fig.update_xaxes(gridcolor="#E9F0EA", zerolinecolor="#DDE4DF")
    fig.update_yaxes(gridcolor="#E9F0EA", zerolinecolor="#DDE4DF")
    return fig


def show(fig: go.Figure) -> None:
    st.plotly_chart(style_fig(fig), config={"displayModeBar": False})


try:
    ins = get_insights()
except FileNotFoundError:
    st.error("The summary file is missing. Run `python src/insights.py` once, then reload this page.")
    st.stop()

overall = ins["overall"]
min_n = ins["min_n"]
sizes = overall["group_sizes"]

st.markdown(
    '<h1 class="ssc-h1">Campus Insights</h1>'
    '<p class="ssc-lead">See where student stress is concentrated and how it differs between groups of '
    f"students. All figures come from a survey of {ins['n_total']} university students (University of "
    "Anbar, Iraq).</p>"
    '<div class="ssc-notice"><p>These are group averages from one university. They do not describe '
    "individual students, cannot show what causes stress, and should not be used to identify or judge "
    "anyone.</p></div>",
    unsafe_allow_html=True,
)

# ---- At a glance -----------------------------------------------------------------------
top_area = max(overall["area_means"], key=overall["area_means"].get)
low_area = min(overall["area_means"], key=overall["area_means"].get)
stats = [
    ("Higher stress group", f"{overall['group_shares']['Higher']:.0f}%",
     f"{sizes['Higher']} of {ins['n_total']} students"),
    ("Highest-scoring area", AREA_NAMES[top_area], f"{overall['area_means'][top_area]:.1f} / 5 on average"),
    ("Lowest-scoring area", AREA_NAMES[low_area], f"{overall['area_means'][low_area]:.1f} / 5 on average"),
]
for col, (label, value, sub) in zip(st.columns(3), stats):
    col.markdown(
        f'<div class="ssc-stat"><p class="k">{esc(label)}</p><p class="v">{esc(value)}</p>'
        f'<p class="s">{esc(sub)}</p></div>',
        unsafe_allow_html=True,
    )

# ---- Three stress groups ---------------------------------------------------------------
with st.container(key="card_groups"):
    st.markdown(
        card_head("donut_small", "Three stress groups",
                  f"The {ins['n_total']} responses fall into three distinct profiles"),
        unsafe_allow_html=True,
    )
    segments = "".join(
        f'<div style="width:{overall["group_shares"][g]}%;background:{GROUP_STYLE[g][0]};color:{GROUP_STYLE[g][1]}">'
        f'{overall["group_shares"][g]:.0f}%</div>'
        for g in ("Lower", "Moderate", "Higher")
    )
    legend = "".join(
        f'<span><i style="background:{GROUP_STYLE[g][0]}"></i><strong>{g}</strong> ({sizes[g]} students): '
        f"{GROUP_NOTES[g]}</span>"
        for g in ("Lower", "Moderate", "Higher")
    )
    st.markdown(
        f'<div class="ssc-stack" role="img" aria-label="Share of students in each stress group">{segments}</div>'
        f'<div class="ssc-stack-legend">{legend}</div>',
        unsafe_allow_html=True,
    )
    profile = pd.DataFrame(overall["group_profile"]).T.rename(columns=AREA_NAMES).round(1)
    profile.index.name = "Stress group"
    with st.expander("See the average score of each group in each area (1 = Never, 5 = Always)"):
        st.table(profile)
        st.caption("The groups are convenient segments of a continuum, not sharply separated "
                   "categories, and they are not medical categories.")

# ---- Compare two groups ----------------------------------------------------------------
labels = {k: v["label"] for k, v in ins["variables"].items()}
with st.container(key="card_compare"):
    st.markdown(
        card_head("compare_arrows", "Compare two groups",
                  "Pick a characteristic and two groups from the survey to compare their average scores"),
        unsafe_allow_html=True,
    )
    chosen = st.pills("Compare students by", list(labels), selection_mode="single",
                      default=list(labels)[0], format_func=labels.get, key="cmp_var",
                      label_visibility="collapsed")
    var = chosen or list(labels)[0]  # pills can be un-selected; fall back to the first one
    vinfo = ins["variables"][var]
    cats = vinfo["categories"]

    col_a, col_b = st.columns(2)
    a = col_a.selectbox("Group A (green bars)", cats, index=0, key=f"a_{var}")
    b = col_b.selectbox("Group B (terracotta bars)", cats, index=1, key=f"b_{var}")

    if a == b:
        st.info("Choose two different groups to compare.")
    else:
        pair = vinfo["pairs"][f"{a}|{b}"]
        na, nb = vinfo["groups"][a]["n"], vinfo["groups"][b]["n"]
        areas = ins["areas"]

        fig = go.Figure()
        fig.add_bar(y=[AREA_NAMES[x] for x in areas], x=[vinfo["groups"][a]["means"][x] for x in areas],
                    orientation="h", name=f"{a} ({na} students)", marker_color=COLOR_A)
        fig.add_bar(y=[AREA_NAMES[x] for x in areas], x=[vinfo["groups"][b]["means"][x] for x in areas],
                    orientation="h", name=f"{b} ({nb} students)", marker_color=COLOR_B)
        fig.update_xaxes(range=[1, 5], tickvals=[1, 2, 3, 4, 5], ticktext=SCALE_LABELS)
        fig.update_yaxes(autorange="reversed")
        fig.update_layout(barmode="group", height=330, margin=dict(l=10, r=10, t=10, b=10),
                          legend=dict(orientation="h", y=-0.18))
        show(fig)

        if pair["small_n"]:
            st.warning(f"One of these groups has fewer than {min_n} students, so the comparison "
                       "would not be reliable. Averages are shown for reference only.")
        else:
            st.markdown("**What stands out**")
            ordered = sorted(areas, key=lambda x: abs(pair["areas"][x]["diff"]), reverse=True)
            for area in ordered:
                r = pair["areas"][area]
                ma, mb = vinfo["groups"][a]["means"][area], vinfo["groups"][b]["means"][area]
                if r["clear"]:
                    higher, lower = (a, b) if r["diff"] > 0 else (b, a)
                    hi, lo = max(ma, mb), min(ma, mb)
                    st.markdown(f"- **{AREA_NAMES[area]}:** {higher} students scored higher than "
                                f"{lower} students ({hi:.1f} vs {lo:.1f} out of 5). "
                                "**This is a clear difference.**")
                else:
                    st.markdown(f"- **{AREA_NAMES[area]}:** no clear difference "
                                f"({a} {ma:.1f}, {b} {mb:.1f}).")
            with st.expander("How do we decide whether a difference is clear?"):
                st.write(
                    "We use a statistical test that asks whether the gap is bigger than chance "
                    "alone would probably produce. A difference counts as clear only when the "
                    "evidence is strong, using a stricter standard than usual because four areas "
                    f"are compared at once. Groups with fewer than {min_n} students are not "
                    "compared. A clear difference between groups does not mean that one thing "
                    "causes the other."
                )

# ---- Who is in each stress group ------------------------------------------------------
with st.container(key="card_mix"):
    st.markdown(
        card_head("groups", f"Stress groups by {labels[var].lower()}",
                  "How each group's students are spread across the three stress groups"),
        unsafe_allow_html=True,
    )
    fig = go.Figure()
    names = [f"{c} ({vinfo['groups'][c]['n']})" for c in cats]
    for g in ("Lower", "Moderate", "Higher"):
        shares = [vinfo["groups"][c]["shares"][g] for c in cats]
        fig.add_bar(y=names, x=shares, name=g, orientation="h", marker_color=GROUP_STYLE[g][0],
                    text=[f"{s:.0f}%" for s in shares], textposition="inside",
                    textfont=dict(color=GROUP_STYLE[g][1]))
    fig.update_layout(barmode="stack", height=90 + 55 * len(cats), margin=dict(l=10, r=10, t=10, b=10),
                      legend=dict(orientation="h", y=-0.25))
    fig.update_xaxes(range=[0, 100], title="% of students in the group")
    fig.update_yaxes(autorange="reversed")
    show(fig)
    st.caption("Numbers in brackets are the number of students. Percentages for small groups "
               "can change a lot with just a few students.")

# ---- Keep in mind ---------------------------------------------------------------------
with st.container(key="card_keep"):
    st.markdown(card_head("info", "Things to keep in mind", warm=True), unsafe_allow_html=True)
    st.markdown(
        "- The survey covers one university at one point in time, and answers are self-reported.\n"
        "- Differences between groups are patterns in this sample. They do not show cause, and they "
        "may not apply to other schools or countries.\n"
        "- Groups with few students (for example postgraduates) cannot be compared reliably.\n"
        "- This is not a diagnostic tool. Students who may need support should be referred to "
        "your guidance and counseling services."
    )
