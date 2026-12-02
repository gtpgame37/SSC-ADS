"""Self-Check: answer 15 statements and see how your answers compare with surveyed students."""
import streamlit as st

from src.scoring import load_reference, score_answers
from ui import esc, icon

CHOICES = ["Never", "Rarely", "Sometimes", "Often", "Always"]

# Wording follows the survey questionnaire (Mendeley Data, DOI 10.17632/428whwsk6c.2).
QUESTIONS = [
    "I feel nervous before or during exams.",
    "I find it difficult to fall asleep because of thinking about studying or examinations.",
    "I have trouble concentrating during lectures.",
    "My mind becomes distracted quickly when I start studying.",
    "I feel irritable or easily angered due to academic pressure.",
    "My mood changes noticeably during examination periods.",
    "I find the curriculum more difficult than I can comprehend.",
    "I feel helpless when coursework accumulates or when there are many university projects.",
    "Tuition fees or living costs represent a psychological burden for me.",
    "Financial pressures affect my concentration and academic performance.",
    "I feel isolated or lonely within the university environment.",
    "I find it difficult to build friendships or maintain positive relationships with classmates.",
    "I feel that my relationship with some professors causes me psychological stress.",
    "I feel sadness or a loss of motivation to continue studying.",
    "I experience insomnia or difficulty sleeping due to persistent thoughts about university matters.",
]

AREA_NAMES = {
    "exam_sleep": "Exams & sleep",
    "study_difficulty": "Studying",
    "financial": "Money",
    "social": "Friends & campus life",
}
CARD_ICONS = {
    "exam_sleep": ("Exams & sleep", "bedtime"),
    "study_difficulty": ("Studying", "menu_book"),
    "financial": ("Money", "payments"),
    "social": ("Friends, campus life & mood", "diversity_3"),
}
GROUP_TEXT = {
    "Lower": "Your answers look like students who report <strong>low stress in all four areas</strong>.",
    "Moderate": (
        "Your answers look like students whose stress is <strong>mostly about exams, sleep and "
        "studying</strong>, with less coming from money or social life."
    ),
    "Higher": (
        "Your answers look like students who feel stress <strong>across studying, money and "
        "social life</strong>, not only exams."
    ),
}
GROUP_STYLE = {
    "Lower": ("#B5E2C9", "#254E3B", "trending_down"),
    "Moderate": ("#CCE5FF", "#0C334D", "trending_flat"),
    "Higher": ("#FFDBD0", "#772F18", "trending_up"),
}


@st.cache_data
def get_reference() -> dict:
    return load_reference()


ref = get_reference()
ITEM_KEYS = [f"q{i}" for i in range(1, 16)]

if "stress_check_started" not in st.session_state:
    st.session_state.stress_check_started = False

PRESET_ANSWERS = {
    g: [CHOICES[int(round(v)) - 1] for v in ref["centroids"][g]] for g in ref["group_order"]
}


def fill_example(group: str) -> None:
    for i, value in enumerate(ref["centroids"][group], start=1):
        st.session_state[f"q{i}"] = CHOICES[int(round(value)) - 1]


def clear_answers() -> None:
    for key in ITEM_KEYS:
        st.session_state[key] = None


def clear_button(col) -> None:
    try:
        col.button("Clear", on_click=clear_answers, key="preset_clear", type="tertiary")
    except Exception:
        col.button("Clear", on_click=clear_answers, key="preset_clear")


# ---- Tree Entry Hero -----------------------------------------------------------------
if not st.session_state.stress_check_started:
    st.markdown(
        """
        <div style="background:rgba(255,255,255,0.9);border:1px solid rgba(37,78,59,0.12);border-radius:28px;padding:36px 24px 28px;text-align:center;box-shadow:0 10px 32px rgba(37,78,59,0.08);margin-bottom:16px;">
          <div style="width:152px;height:152px;margin:0 auto 16px;border-radius:9999px;background:radial-gradient(circle,rgba(181,226,201,0.72) 0%,rgba(233,240,234,0.35) 70%,transparent 100%);display:flex;align-items:center;justify-content:center;">
            <svg width="104" height="104" viewBox="0 0 140 140" fill="none" xmlns="http://www.w3.org/2000/svg">
              <ellipse cx="70" cy="124" rx="34" ry="6" fill="#254E3B" fill-opacity="0.18" />
              <path d="M70 122V74" stroke="#5C4033" stroke-width="6.5" stroke-linecap="round" />
              <path d="M70 94L53 81" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round" />
              <path d="M70 86L87 73" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round" />
              <circle cx="48" cy="70" r="24" fill="#3D6652" />
              <circle cx="92" cy="70" r="24" fill="#2E5A44" />
              <circle cx="70" cy="48" r="29" fill="#254E3B" />
              <circle cx="57" cy="56" r="19" fill="#4B7A63" />
              <circle cx="83" cy="57" r="18" fill="#36624D" />
              <circle cx="62" cy="39" r="4" fill="#B5E2C9" />
              <circle cx="81" cy="47" r="3.4" fill="#B5E2C9" />
              <circle cx="46" cy="65" r="3.4" fill="#B5E2C9" />
              <circle cx="93" cy="64" r="4" fill="#B5E2C9" />
            </svg>
          </div>
          <div style="display:inline-block;background:#E9F0EA;color:#254E3B;font-size:12px;font-weight:600;padding:5px 14px;border-radius:9999px;margin-bottom:10px;">
            100% private in your browser · 15 quick statements
          </div>
          <h1 class="ssc-h1" style="text-align:center;">Take a breath. Check in with your mind.</h1>
          <p class="ssc-lead" style="margin:0 auto;">
            A quiet, 2-minute reflection across 15 everyday university moments—compared privately against
            <strong style="color:#254E3B;">"""
        + f"{ref['n_respondents']} surveyed students"
        + """</strong>. Nothing is stored.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        if st.button("🌱 Begin your stress check", type="primary", use_container_width=True):
            st.session_state.stress_check_started = True
            st.rerun()
    st.stop()


# ---- Assessment View -----------------------------------------------------------------
if st.button("← Back to Tree Screen", key="back_to_tree"):
    st.session_state.stress_check_started = False
    st.rerun()

answers = [st.session_state.get(k) for k in ITEM_KEYS]
active_preset = next((g for g, vals in PRESET_ANSWERS.items() if answers == vals), None)

st.markdown(
    '<h1 class="ssc-h1">Student Stress Check</h1>'
    '<p class="ssc-lead">How is student life affecting you? Tell us how often each statement '
    f"applies to you, and see how you compare with {ref['n_respondents']} university students "
    "who took part in a survey.</p>"
    '<div class="ssc-notice">' + icon("verified_user") + "<p>Not a medical or psychological "
    "diagnosis. Your answers are used only while you are on this page and are not stored by "
    "this app.</p></div>",
    unsafe_allow_html=True,
)

# ---- Preset explorer -----------------------------------------------------------------
with st.container(key="card_presets"):
    left, right = st.columns([5, 6], vertical_alignment="center")
    left.markdown(
        '<p class="ssc-title">Curious first?</p>'
        '<p class="ssc-sub">Preview what a typical student in each group looks like:</p>',
        unsafe_allow_html=True,
    )
    with right:
        b1, b2, b3, b4 = st.columns(4)
        for col, group in zip((b1, b2, b3), ("Lower", "Moderate", "Higher")):
            col.button(
                group,
                on_click=fill_example,
                args=(group,),
                key=f"preset_{group}",
                type="primary" if active_preset == group else "secondary",
            )
        clear_button(b4)

# ---- Statement cards -----------------------------------------------------------------
in_areas = {q for items in ref["dimensions"].values() for q in items}
extra_items = [int(q[1:]) for q in ref["item_cols"] if q not in in_areas]

for area, items in ref["dimensions"].items():
    title, icon_name = CARD_ICONS[area]
    numbers = [int(q[1:]) for q in items] + (extra_items if area == "social" else [])
    with st.container(key=f"card_{area}"):
        st.markdown(
            '<div class="ssc-card-head"><span class="ssc-icon-circle">' + icon(icon_name) + "</span>"
            f'<div><p class="ssc-headline-md">{esc(title)}</p>'
            f'<p class="ssc-label-sm">{len(numbers)} statements</p></div></div>',
            unsafe_allow_html=True,
        )
        for pos, n in enumerate(numbers):
            st.markdown(f'<p class="ssc-q">{esc(QUESTIONS[n - 1])}</p>', unsafe_allow_html=True)
            st.pills(
                QUESTIONS[n - 1],
                CHOICES,
                selection_mode="single",
                key=f"q{n}",
                label_visibility="collapsed",
            )
            if pos < len(numbers) - 1:
                st.markdown('<hr class="ssc-sep">', unsafe_allow_html=True)

# ---- Progress ------------------------------------------------------------------------
answered = sum(a is not None for a in answers)
hint = "Ready to view your match" if answered == 15 else "Answer all 15 to see your match"
st.markdown(
    '<div class="ssc-progress-top">'
    f'<span class="ssc-progress-count">{answered} of 15 answered</span>'
    f'<span class="ssc-label-sm">{hint}</span></div>'
    f'<div class="ssc-track"><div class="ssc-fill" style="width:{answered / 15 * 100:.0f}%"></div></div>',
    unsafe_allow_html=True,
)

# ---- Results -------------------------------------------------------------------------
if answered == 15:
    result = score_answers([CHOICES.index(a) + 1 for a in answers], ref)
    group = result["group"]
    chip_bg, chip_fg, chip_icon = GROUP_STYLE[group]

    ranked = sorted(result["dimensions"].items(), key=lambda kv: kv[1]["percentile"], reverse=True)
    top_dim, top = ranked[0]
    stand_dim = top_dim if top["percentile"] >= 67 else None

    rows = []
    for dim, vals in ranked:
        p = vals["percentile"]
        pct_text = f"Higher than ~{p}% of students" if p >= 50 else f"Lower than ~{100 - p}% of students"
        stand = " stand" if dim == stand_dim else ""
        fill = max(1.5, (vals["score"] - 1) / 4 * 100)
        avg_pos = (vals["cohort_mean"] - 1) / 4 * 100
        rows.append(
            '<div class="ssc-row">'
            f'<div><p class="ssc-row-name">{esc(AREA_NAMES[dim])}</p>'
            f'<p class="ssc-row-pct{stand}">{pct_text}</p></div>'
            f'<div class="ssc-bar"><div class="ssc-bar-fill{stand}" style="width:{fill:.1f}%"></div>'
            f'<div class="ssc-avg" style="left:{avg_pos:.1f}%" '
            f'title="Survey average: {vals["cohort_mean"]:.1f}"></div></div>'
            f'<div class="ssc-val">{vals["score"]:.1f}</div></div>'
        )
    stand_html = (
        f'<p class="ssc-sub"><strong>Where you stand out most:</strong> {esc(AREA_NAMES[stand_dim])}.</p>'
        if stand_dim
        else ""
    )

    with st.container(key="card_results"):
        st.markdown(
            '<div class="ssc-top"><span class="ssc-eyebrow">Your closest match</span>'
            f'<span class="ssc-chip" style="background:{chip_bg};color:{chip_fg}">{icon(chip_icon, 16)}'
            f'<span>{ref["group_sizes"][group]} of {ref["n_respondents"]} students</span></span></div>'
            f'<h2 class="ssc-headline-lg">{group} stress group</h2>'
            f'<p class="ssc-lead">{GROUP_TEXT[group]}</p>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="ssc-top"><p class="ssc-title">Where you stand in each area</p>'
            '<div class="ssc-legend"><span class="item"><span class="ssc-swatch"></span>Your score</span>'
            '<span class="item"><span class="ssc-tick"></span>Survey average</span></div></div>'
            '<div class="ssc-bars">' + "".join(rows) + "</div>" + stand_html,
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="ssc-next"><div class="ssc-card-head">' + icon("support_agent")
            + '<p class="ssc-title">What you can do next</p></div><ul>'
            "<li>Talk with a guidance counselor or your campus support services. They can help "
            "whatever your result is.</li>"
            "<li>Share how you feel with someone you trust, such as a friend, family member or teacher.</li>"
            "<li>If you ever feel unsafe or think about harming yourself, contact your local emergency "
            "number or a crisis line right away.</li></ul></div>",
            unsafe_allow_html=True,
        )
        with st.expander("How was this worked out?"):
            st.write(
                "Your 15 answers were compared with the average answers of three groups of surveyed "
                f"students (University of Anbar, Iraq, {ref['n_respondents']} students), and the "
                "closest group was chosen. Each area is the average of its related statements, and "
                "the bars run from 1 (Never) to 5 (Always). The groups describe this survey sample "
                "only. They are not medical categories, and this tool cannot tell you whether you "
                "need support."
            )
