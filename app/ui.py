"""Shared look and feel for the Student Stress Check app.

The visual language (botanical palette, frosted cards, top navigation bar, swaying tree and
always-on floating particles) follows the student_stress_check_dashboard.html design reference.
All pages get it through the router in app.py, which calls inject_css(), render_particles() and
render_topnav() once per run.
"""
import base64
import html
import random

import streamlit as st


# --------------------------------------------------------------------------------------
# Theme helpers (Light / Dark icon toggle in top-right bar)
# --------------------------------------------------------------------------------------
def get_theme() -> str:
    if "ssc_theme" not in st.session_state or st.session_state.ssc_theme not in ("light", "dark"):
        st.session_state.ssc_theme = "light"
    return st.session_state.ssc_theme


def toggle_theme() -> None:
    st.session_state.ssc_theme = "dark" if get_theme() == "light" else "light"


# --------------------------------------------------------------------------------------
# Stylesheet
# --------------------------------------------------------------------------------------
LIGHT_VARS = """
  --primary: #254E3B; --on-primary: #FFFFFF; --primary-container: #3D6652;
  --on-primary-container: #B5E2C9; --secondary: #97472E; --secondary-container: #FFDBD0;
  --on-secondary-container: #772F18; --tertiary-container: #CCE5FF; --on-tertiary-container: #0C334D;
  --surface: #F4FBF6; --surface-lowest: #FFFFFF; --surface-low: #EFF5F0; --surface-container: #E9F0EA;
  --surface-high: #E3EAE5; --surface-highest: #DDE4DF; --on-surface: #161D1A;
  --on-surface-variant: #414944; --outline-variant: #C1C8C2;
  --icon-outline: #161D1A;
  --card-border: rgba(37, 78, 59, 0.10);
  --card-bg: rgba(255, 255, 255, 0.95);
  --topnav-bg: rgba(244, 251, 246, 0.88);
  --bg-gradient: radial-gradient(circle at 50% 15%, #F8FCF9 0%, #EDF5EF 58%, #E4EFE7 100%);
  --pill-bg: #FFFFFF;
  --pill-border: rgba(37, 78, 59, 0.25);
  --answer-pill-bg: #FFFFFF;
  --answer-pill-hover-bg: #E9F0EA;
  --answer-pill-text: #161D1A;
  --answer-pill-active-bg: #254E3B;
  --answer-pill-active-hover-bg: #3D6652;
  --answer-pill-active-text: #FFFFFF;
"""

DARK_VARS = """
  --primary: #6FCF97; --on-primary: #0B1F15; --primary-container: #254E3B;
  --on-primary-container: #D8F5E3; --secondary: #F29B7E; --secondary-container: #4A2216;
  --on-secondary-container: #FFDAD0; --tertiary-container: #1B3B54; --on-tertiary-container: #D2EBFF;
  --surface: #0E1712; --surface-lowest: #14211A; --surface-low: #17261E; --surface-container: #1D2E25;
  --surface-high: #23372C; --surface-highest: #2A4134; --on-surface: #FFFFFF;
  --on-surface-variant: #C4D2CA; --outline-variant: #3E5447;
  --icon-outline: #FFFFFF;
  --card-border: rgba(181, 226, 201, 0.14);
  --card-bg: rgba(20, 33, 26, 0.94);
  --topnav-bg: rgba(14, 23, 18, 0.90);
  --bg-gradient: radial-gradient(circle at 50% 15%, #16261E 0%, #0E1712 60%, #09100C 100%);
  --pill-bg: #17261E;
  --pill-border: rgba(181, 226, 201, 0.25);
  --answer-pill-bg: #FFFFFF;
  --answer-pill-hover-bg: #E9F0EA;
  --answer-pill-text: #161D1A;
  --answer-pill-active-bg: #254E3B;
  --answer-pill-active-hover-bg: #3D6652;
  --answer-pill-active-text: #FFFFFF;
"""

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ---- Fonts ---------------------------------------------------------------------- */
html, body, .stApp, [data-testid="stAppViewContainer"] {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--on-surface);
}
.stApp :where(p, h1, h2, h3, h4, h5, h6, li, label, span, div, a, button, input, textarea, summary) {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}
.ssc-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  vertical-align: middle;
  flex: 0 0 auto;
  color: var(--icon-outline);
}
.ssc-icon svg {
  width: 1em;
  height: 1em;
  display: block;
  stroke: currentColor;
}

/* ---- Atmosphere: gradient backdrop; particles stay strictly in the background ----- */
html { background: var(--bg-gradient) fixed; min-height: 100vh; }
body { background: transparent; }
.stApp { background: transparent !important; position: relative; z-index: 5; }
[data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"],
[data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
  position: relative;
  z-index: 5;
  background: transparent !important;
}
header[data-testid="stHeader"], [data-testid="stDecoration"] { display: none !important; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] { display: none !important; }

/* CSS-only background particles: always behind main content, never intercept clicks */
.ssc-spore {
  position: fixed; bottom: -20px; z-index: 0; border-radius: 50%;
  background: rgba(61, 102, 82, 0.25); pointer-events: none !important;
  animation: sscFloat linear infinite;
}
.ssc-spore.leaf { border-radius: 70% 30% 70% 30%; }
body.ssc-js-particles .ssc-spore { display: none; }
@keyframes sscFloat {
  0%   { transform: translate3d(0, 0, 0) rotate(0deg); opacity: 0; }
  10%  { opacity: 1; }
  90%  { opacity: 1; }
  100% { transform: translate3d(40px, -112vh, 0) rotate(240deg); opacity: 0; }
}
.st-key-ssc_fx,
[data-testid="stLayoutWrapper"]:has(> .st-key-ssc_fx),
[data-testid="stElementContainer"]:has(> .st-key-ssc_fx),
.st-key-ssc_fx iframe {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  width: 0 !important;
  height: 0 !important;
  min-width: 0 !important;
  min-height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
  border: 0 !important;
  overflow: hidden !important;
  pointer-events: none !important;
  z-index: 0 !important;
}

/* ---- Page frame ----------------------------------------------------------------- */
[data-testid="stMainBlockContainer"], .block-container { max-width: 56rem; padding: 6rem 1.5rem 4rem 1.5rem; }
@media (max-width: 640px) { [data-testid="stMainBlockContainer"], .block-container { padding: 5.25rem 1rem 3rem 1rem; } }

/* ---- Top navigation bar (frosted glass) ------------------------------------------ */
.st-key-topnav {
  position: fixed; top: 0; left: 0; right: 0; z-index: 1000; height: 64px; box-sizing: border-box;
  display: flex !important; flex-direction: row !important; align-items: center; justify-content: space-between;
  flex-wrap: nowrap !important; gap: 12px !important;
  padding: 0 max(1rem, calc((100vw - 56rem) / 2 + 1.5rem));
  background: var(--topnav-bg); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--card-border);
}
.st-key-topnav > * { width: auto !important; min-width: 0; flex: 0 0 auto; margin: 0 !important; }
.ssc-brand { display: flex; align-items: center; gap: 10px; }
.ssc-brand-dot {
  width: 36px; height: 36px; border-radius: 9999px; background: var(--primary); color: #FFFFFF !important;
  display: inline-flex; align-items: center; justify-content: center; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.12); flex: 0 0 auto;
}
.ssc-brand-dot .ssc-icon { color: #FFFFFF !important; }
.ssc-brand-text { display: flex; flex-direction: column; line-height: 1.2; }
.ssc-brand-name { font-weight: 700; font-size: 16px; letter-spacing: -0.2px; color: var(--on-surface) !important; white-space: nowrap; }
.ssc-brand-sub { font-size: 11px; color: var(--on-surface-variant) !important; white-space: nowrap; }
.st-key-topnav [data-testid="stMarkdownContainer"] p { margin: 0; }

.st-key-navpills {
  display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; align-items: center;
  gap: 4px !important; padding: 4px; border-radius: 9999px;
  background: var(--surface-container); border: 1px solid var(--card-border);
}
.st-key-navpills > * { width: auto !important; flex: 0 0 auto; margin: 0 !important; }
.st-key-navpills a[data-testid="stPageLink-NavLink"] {
  padding: 6px 16px; min-height: 0; border-radius: 9999px; text-decoration: none; transition: background-color 160ms ease, color 160ms ease;
}
.st-key-navpills a[data-testid="stPageLink-NavLink"] p { margin: 0; font-size: 14px; font-weight: 500; color: var(--on-surface-variant) !important; white-space: nowrap; }
.st-key-navpills a[data-testid="stPageLink-NavLink"]:hover { background: var(--surface-high); }
.st-key-navpills a[data-testid="stPageLink-NavLink"]:hover p { color: var(--on-surface) !important; }
.st-key-navpills a[data-testid="stPageLink-NavLink"][aria-current="page"] { background: var(--primary); box-shadow: 0 1px 3px rgba(22, 29, 26, 0.18); }
.st-key-navpills a[data-testid="stPageLink-NavLink"][aria-current="page"] * { color: var(--on-primary) !important; font-weight: 600; }

/* Circular icon button on the far right for Light / Dark toggle */
.st-key-theme_toggle button {
  width: 38px !important; height: 38px !important; min-height: 38px !important; padding: 0 !important;
  border-radius: 9999px !important; background: var(--surface-container) !important;
  color: var(--icon-outline) !important; border: 1px solid var(--card-border) !important;
  display: inline-flex !important; align-items: center !important; justify-content: center !important;
  box-shadow: 0 1px 2px rgba(22, 29, 26, 0.08) !important; transition: all 150ms ease !important;
}
.st-key-theme_toggle button:hover {
  background: var(--surface-high) !important; border-color: var(--primary) !important;
}
.st-key-theme_toggle button p { margin: 0 !important; font-size: 16px !important; line-height: 1 !important; color: var(--icon-outline) !important; }

@media (max-width: 640px) {
  .st-key-topnav { height: 56px; }
  .ssc-brand-sub { display: none; }
  .ssc-brand-name { font-size: 15px; }
  .st-key-navpills a[data-testid="stPageLink-NavLink"] { padding: 5px 12px; }
  .st-key-navpills a[data-testid="stPageLink-NavLink"] p { font-size: 12px; }
  .st-key-theme_toggle button { width: 34px !important; height: 34px !important; min-height: 34px !important; }
}
@media (max-width: 520px) { .ssc-brand-text { display: none; } }

/* ---- Type scale & general markdown text ------------------------------------------- */
.ssc-h1, [data-testid="stMainBlockContainer"] h1 { font-size: 30px; line-height: 38px; letter-spacing: -0.6px; font-weight: 700; color: var(--on-surface) !important; margin: 0 0 8px 0; }
[data-testid="stMainBlockContainer"] h2, .ssc-headline-lg { font-size: 24px; line-height: 32px; font-weight: 600; letter-spacing: -0.4px; color: var(--on-surface) !important; margin: 0; }
[data-testid="stMainBlockContainer"] h3, .ssc-headline-md { font-size: 18px; line-height: 26px; font-weight: 600; letter-spacing: -0.2px; color: var(--on-surface) !important; margin: 0; }
.ssc-lead { font-size: 16px; line-height: 26px; color: var(--on-surface-variant) !important; max-width: 65ch; margin: 0; }
.ssc-title { font-size: 16px; line-height: 24px; font-weight: 600; letter-spacing: -0.1px; color: var(--on-surface) !important; margin: 0; }
.ssc-sub { font-size: 14px; line-height: 22px; color: var(--on-surface-variant) !important; margin: 0; }
.ssc-label-sm { font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: .2px; color: var(--on-surface-variant) !important; margin: 0; }
.ssc-q { font-size: 16px; line-height: 26px; color: var(--on-surface) !important; margin: 0 0 4px 0; }
[data-testid="stMainBlockContainer"] [data-testid="stMarkdownContainer"] p,
[data-testid="stMainBlockContainer"] [data-testid="stMarkdownContainer"] li {
  color: var(--on-surface-variant);
}
[data-testid="stMainBlockContainer"] [data-testid="stMarkdownContainer"] strong {
  color: var(--on-surface);
}
[data-testid="stMainBlockContainer"] h1 a,
[data-testid="stMainBlockContainer"] h2 a,
[data-testid="stMainBlockContainer"] h3 a,
.ssc-hero-title a,
[data-testid="stHeaderActionElements"],
[data-testid="stHeadingActionElements"] {
  display: none !important;
  visibility: hidden !important;
}
@media (max-width: 640px) { .ssc-h1, [data-testid="stMainBlockContainer"] h1 { font-size: 24px; line-height: 32px; letter-spacing: -0.4px; } }

/* ---- Notice ---------------------------------------------------------------------- */
.ssc-notice { display: flex; gap: 10px; align-items: flex-start; background: var(--surface-container); border-radius: 16px; padding: 16px; margin-top: 16px; }
.ssc-notice .ssc-icon { color: var(--icon-outline) !important; margin-top: 2px; }
.ssc-notice p { margin: 0; font-size: 14px; line-height: 22px; color: var(--on-surface-variant) !important; }

/* ---- Cards: any container whose key starts with card_ ---------------------------- */
[class*="st-key-card_"] {
  background: var(--card-bg) !important; -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
  border: 1px solid var(--card-border) !important; border-radius: 20px; padding: 24px;
  box-shadow: 0 4px 20px rgba(22, 29, 26, 0.06); gap: 1rem;
  color: var(--on-surface) !important;
}
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] p,
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] li { font-size: 14px; line-height: 22px; color: var(--on-surface-variant) !important; }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] strong { color: var(--on-surface) !important; }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] code { background: var(--surface-container); color: var(--on-surface) !important; border-radius: 6px; padding: 2px 6px; font-size: 12px; }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] a { color: var(--primary) !important; font-weight: 500; }
.ssc-card-head { display: flex; align-items: center; gap: 12px; }
.ssc-card-head p { margin: 0; }
.ssc-icon-circle {
  display: inline-flex; align-items: center; justify-content: center; width: 40px; height: 40px; flex: 0 0 auto;
  border-radius: 9999px; background: var(--surface-container); color: var(--icon-outline) !important;
}
.ssc-icon-circle .ssc-icon { color: var(--icon-outline) !important; }
.ssc-icon-circle.warm { background: var(--secondary-container); color: var(--icon-outline) !important; }
.ssc-icon-circle.warm .ssc-icon { color: var(--icon-outline) !important; }
.ssc-sep { border: 0; border-top: 1px solid var(--surface-container); margin: 8px 0 4px 0; }

/* ---- Landing hero: tree, aura and cue ------------------------------------------- */
.st-key-ssc_hero {
  display: flex !important;
  flex-direction: column !important;
  min-height: 68vh;
  align-items: center !important;
  justify-content: center !important;
  text-align: center !important;
  gap: 0;
  animation: sscFadeIn 0.28s cubic-bezier(0.16, 1, 0.3, 1);
}
.st-key-ssc_hero > div,
.st-key-ssc_hero [data-testid="stElementContainer"],
.st-key-ssc_hero [data-testid="stMarkdownContainer"],
.st-key-ssc_hero [data-testid="stMarkdownContainer"] > div {
  width: 100% !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  text-align: center !important;
}
.st-key-ssc_test { gap: 1.5rem; animation: sscFadeIn 0.28s cubic-bezier(0.16, 1, 0.3, 1); }
@keyframes sscFadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }

.st-key-tree_hero { position: relative; width: fit-content !important; max-width: 100%; margin: 0 auto 8px auto; align-items: center; gap: 0; border-radius: 28px; }
.st-key-tree_hero > [data-testid="stElementContainer"]:has(button),
.st-key-tree_hero > [data-testid="stLayoutWrapper"]:has(button) {
  position: absolute !important; inset: 0; width: 100% !important; height: 100% !important; margin: 0 !important; opacity: 0; z-index: 5;
}
.st-key-tree_hero [data-testid="stButton"], .st-key-tree_hero .stButton { width: 100% !important; height: 100% !important; }
.st-key-tree_hero button { width: 100% !important; height: 100% !important; cursor: pointer; border-radius: 28px; }
.st-key-tree_hero:has(button:focus-visible) { outline: 3px solid var(--primary); outline-offset: 6px; }

.ssc-tree-aura {
  width: 216px;
  height: 216px;
  min-width: 216px;
  max-width: 216px;
  min-height: 216px;
  max-height: 216px;
  aspect-ratio: 1 / 1;
  flex: 0 0 auto;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px auto;
  background: radial-gradient(circle, rgba(181, 226, 201, 0.42) 0%, rgba(233, 240, 234, 0.14) 65%, transparent 100%);
  border: 1px solid var(--card-border);
  animation: sscPulseAura 3.4s ease-in-out infinite;
  transition: transform 0.28s cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 0.28s ease;
}
.ssc-tree-aura img {
  width: 144px;
  height: 144px;
  object-fit: contain;
  transform-origin: 70px 122px;
  animation: sscSway 4.8s ease-in-out infinite;
}
.st-key-tree_hero:hover .ssc-tree-aura { transform: scale(1.07); box-shadow: 0 20px 48px rgba(37, 78, 59, 0.24), 0 0 0 12px rgba(181, 226, 201, 0.35); animation-play-state: paused; }
.st-key-tree_hero:active .ssc-tree-aura { transform: scale(0.98); }
@keyframes sscPulseAura {
  0%, 100% { box-shadow: 0 12px 32px rgba(37, 78, 59, 0.14), 0 0 0 0 rgba(37, 78, 59, 0.22); }
  50%      { box-shadow: 0 18px 42px rgba(37, 78, 59, 0.2), 0 0 0 16px rgba(37, 78, 59, 0); }
}
@keyframes sscSway { 0%, 100% { transform: rotate(-1.6deg); } 50% { transform: rotate(1.6deg); } }
.ssc-cue-wrap { display: flex; justify-content: center; margin-bottom: 20px; }
.ssc-cue {
  display: inline-flex; align-items: center; gap: 8px; background: var(--pill-bg); color: var(--on-surface) !important; border: 1px solid var(--pill-border);
  padding: 8px 16px; border-radius: 9999px; font-size: 14px; font-weight: 600; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.08);
  transition: background-color 160ms ease, color 160ms ease; animation: sscBob 2.4s ease-in-out infinite;
}
@keyframes sscSway { 0%, 100% { transform: rotate(-1.6deg); } 50% { transform: rotate(1.6deg); } }
.ssc-cue-wrap { display: flex; justify-content: center; margin-bottom: 20px; }
.ssc-cue {
  display: inline-flex; align-items: center; gap: 8px; background: var(--pill-bg); color: var(--on-surface) !important; border: 1px solid var(--pill-border);
  padding: 8px 16px; border-radius: 9999px; font-size: 14px; font-weight: 600; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.08);
  transition: background-color 160ms ease, color 160ms ease; animation: sscBob 2.4s ease-in-out infinite;
}
.ssc-cue .ssc-icon { color: var(--icon-outline) !important; }
.st-key-tree_hero:hover .ssc-cue { background: var(--primary); color: var(--on-primary) !important; }
.st-key-tree_hero:hover .ssc-cue .ssc-icon { color: var(--on-primary) !important; }
@keyframes sscBob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
.ssc-hero-title {
  font-size: 36px; line-height: 44px; font-weight: 700; letter-spacing: -0.8px;
  color: var(--on-surface) !important; opacity: 1 !important;
  max-width: 36rem; width: 100%; margin: 12px auto 12px auto !important; text-align: center !important;
}
.ssc-hero-lead {
  font-size: 16px; line-height: 26px; color: var(--on-surface-variant) !important; opacity: 1 !important;
  max-width: 34rem; width: 100%; margin: 0 auto 28px auto !important; text-align: center !important;
}
.ssc-hero-lead strong { color: var(--on-surface) !important; font-weight: 600; }
.ssc-chips { display: flex !important; flex-wrap: wrap; align-items: center; justify-content: center !important; gap: 12px; width: 100%; margin: 0 auto !important; }
.ssc-chip-soft { display: inline-flex; align-items: center; gap: 6px; background: var(--surface-container); padding: 6px 12px; border-radius: 9999px; font-size: 12px; color: var(--on-surface-variant) !important; }
.ssc-chip-soft .ssc-icon { color: var(--icon-outline) !important; }
@media (max-width: 640px) {
  .ssc-tree-aura { width: 192px; height: 192px; }
  .ssc-tree-aura img { width: 128px; height: 128px; }
  .ssc-hero-title { font-size: 28px; line-height: 36px; }
}

/* ---- Back buttons and badges ----------------------------------------------------- */
.st-key-back_top button, .st-key-back_bottom button {
  border-radius: 9999px; background: var(--pill-bg); color: var(--on-surface); border: 1px solid var(--outline-variant);
  font-weight: 600; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.06); transition: all 160ms ease;
}
.st-key-back_top button p, .st-key-back_bottom button p { color: inherit; font-weight: 600; font-size: 14px; }
.st-key-back_top button:hover { background: var(--surface-container); border-color: var(--primary); }
.st-key-back_bottom { align-items: center; margin-top: 8px; }
.st-key-back_bottom button { padding: 10px 28px; border-color: var(--pill-border); }
.st-key-back_bottom button:hover { background: var(--primary); color: var(--on-primary); border-color: var(--primary); }
.ssc-badge { display: inline-block; font-size: 12px; font-weight: 500; color: var(--on-surface-variant) !important; background: var(--surface-container); padding: 6px 12px; border-radius: 9999px; }
.ssc-right { text-align: right; }
@media (max-width: 640px) { .ssc-right { text-align: left; } }

/* ---- Preset bar buttons ---------------------------------------------------------- */
[class*="st-key-card_presets"] button { border-radius: 9999px; border: none; font-weight: 500; transition: background-color 140ms ease; }
[class*="st-key-card_presets"] button p { font-weight: 500; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"] { background: var(--surface-container); color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"]:hover { background: var(--surface-high); color: var(--on-surface); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] { background: var(--primary) !important; color: var(--on-primary) !important; box-shadow: 0 3px 10px rgba(37, 78, 59, 0.22); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] p { color: var(--on-primary) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"]:hover { background: var(--primary-container) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"] { background: transparent; color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"]:hover { background: var(--surface-container); color: var(--on-surface); }

/* ---- Answer pills ---------------------------------------------------------------- */
[data-testid="stBaseButton-pills"],
[data-testid="stBaseButton-pills"] *,
button[kind="pills"],
button[kind="pills"] *,
[class*="st-key-card_"] button[kind*="pills"],
[class*="st-key-card_"] button[kind*="pills"] *,
[class*="st-key-card_"] [data-testid*="pills"] button,
[class*="st-key-card_"] [data-testid*="pills"] button * {
  color: var(--answer-pill-text) !important;
}
[data-testid="stBaseButton-pills"],
button[kind="pills"],
[class*="st-key-card_"] button[kind*="pills"],
[class*="st-key-card_"] [data-testid*="pills"] button {
  border-radius: 9999px !important;
  background: var(--answer-pill-bg) !important;
  border: 1px solid rgba(22, 29, 26, 0.18) !important;
  padding: 6px 16px !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  transition: all 140ms ease !important;
}
[data-testid="stBaseButton-pills"]:hover,
button[kind="pills"]:hover,
[class*="st-key-card_"] button[kind*="pills"]:hover,
[class*="st-key-card_"] [data-testid*="pills"] button:hover {
  background: var(--answer-pill-hover-bg) !important;
  border-color: var(--primary) !important;
}

[data-testid="stBaseButton-pillsActive"],
[data-testid="stBaseButton-pillsActive"] *,
button[kind="pillsActive"],
button[kind="pillsActive"] *,
[class*="st-key-card_"] button[kind*="pillsActive"],
[class*="st-key-card_"] button[kind*="pillsActive"] *,
[class*="st-key-card_"] button[aria-pressed="true"],
[class*="st-key-card_"] button[aria-pressed="true"] * {
  color: var(--answer-pill-active-text) !important;
}
[data-testid="stBaseButton-pillsActive"],
button[kind="pillsActive"],
[class*="st-key-card_"] button[kind*="pillsActive"],
[class*="st-key-card_"] button[aria-pressed="true"] {
  border-radius: 9999px !important;
  background: var(--answer-pill-active-bg) !important;
  border: 1px solid var(--answer-pill-active-bg) !important;
  padding: 6px 16px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.22) !important;
}
[data-testid="stBaseButton-pillsActive"]:hover,
button[kind="pillsActive"]:hover,
[class*="st-key-card_"] button[kind*="pillsActive"]:hover,
[class*="st-key-card_"] button[aria-pressed="true"]:hover {
  background: var(--answer-pill-active-hover-bg) !important;
  border-color: var(--answer-pill-active-hover-bg) !important;
}

/* ---- Progress: sticky card at the bottom of the viewport ------------------------- */
.st-key-card_progress,
[data-testid="stLayoutWrapper"]:has(> .st-key-card_progress),
[data-testid="stElementContainer"]:has(> .st-key-card_progress) { position: sticky; bottom: 16px; z-index: 20; }
.st-key-card_progress { padding: 20px; gap: 0; border-color: var(--pill-border) !important; box-shadow: 0 10px 30px rgba(22, 29, 26, 0.14); }
.ssc-progress-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }
.ssc-progress-count { font-size: 14px; font-weight: 600; color: var(--on-surface) !important; font-variant-numeric: tabular-nums; }
.ssc-track { width: 100%; height: 10px; border-radius: 9999px; background: var(--surface-container); overflow: hidden; }
.ssc-fill { height: 100%; border-radius: 9999px; background: var(--primary); transition: width 300ms ease; }

/* ---- Results --------------------------------------------------------------------- */
[class*="st-key-card_results"] { padding: 32px; gap: 1.5rem; }
@media (max-width: 640px) { [class*="st-key-card_results"] { padding: 20px; } }
.ssc-eyebrow { font-size: 12px; font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: var(--on-surface-variant) !important; }
.ssc-chip { display: inline-flex; align-items: center; gap: 4px; border-radius: 9999px; padding: 4px 16px; font-size: 12px; font-weight: 500; font-variant-numeric: tabular-nums; }
.ssc-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
.ssc-bars { background: var(--surface-low); border-radius: 16px; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
.ssc-row { display: grid; grid-template-columns: 1fr; gap: 8px; align-items: center; }
@media (min-width: 640px) { .ssc-row { grid-template-columns: 4fr 7fr 1fr; } }
.ssc-row-name { font-size: 14px; line-height: 20px; font-weight: 500; color: var(--on-surface) !important; margin: 0; }
.ssc-row-pct { font-size: 12px; line-height: 16px; font-weight: 500; color: var(--on-surface-variant) !important; margin: 0; font-variant-numeric: tabular-nums; }
.ssc-row-pct.stand { color: var(--secondary) !important; }
.ssc-bar { position: relative; height: 12px; border-radius: 9999px; background: var(--surface-highest); }
.ssc-bar-fill { height: 100%; border-radius: 9999px; background: var(--primary); }
.ssc-bar-fill.stand { background: var(--secondary); }
.ssc-avg { position: absolute; top: -4px; height: 20px; width: 2px; background: var(--on-surface); }
.ssc-val { text-align: right; font-size: 14px; font-weight: 500; color: var(--on-surface) !important; font-variant-numeric: tabular-nums; }
.ssc-legend { display: flex; align-items: center; gap: 16px; font-size: 12px; font-weight: 500; color: var(--on-surface-variant) !important; }
.ssc-legend span.item { display: inline-flex; align-items: center; gap: 4px; }
.ssc-swatch { width: 12px; height: 12px; border-radius: 4px; background: var(--primary); display: inline-block; }
.ssc-tick { width: 2px; height: 14px; background: var(--on-surface); display: inline-block; }
.ssc-next { background: var(--surface-container); border-radius: 16px; padding: 24px; }
.ssc-next .ssc-card-head { gap: 8px; }
.ssc-next ul { margin: 8px 0 0 0; padding-left: 24px; font-size: 14px; line-height: 22px; color: var(--on-surface-variant) !important; }
.ssc-next li { margin-bottom: 4px; }

/* ---- Campus Insights ------------------------------------------------------------- */
.ssc-stat {
  background: var(--card-bg) !important; -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
  border: 1px solid var(--card-border) !important; border-radius: 20px; padding: 20px;
  box-shadow: 0 4px 20px rgba(22, 29, 26, 0.06); height: 100%;
}
.ssc-stat .k { font-size: 12px; font-weight: 500; letter-spacing: .06em; text-transform: uppercase; color: var(--on-surface-variant) !important; margin: 0 0 4px 0; }
.ssc-stat .v { font-size: 26px; line-height: 32px; font-weight: 700; letter-spacing: -0.4px; color: var(--on-surface) !important; margin: 0; font-variant-numeric: tabular-nums; }
.ssc-stat .s { font-size: 12px; color: var(--on-surface-variant) !important; margin: 4px 0 0 0; }
.ssc-stack { display: flex; width: 100%; height: 36px; border-radius: 9999px; overflow: hidden; font-size: 12px; font-weight: 600; box-shadow: inset 0 1px 3px rgba(22, 29, 26, 0.12); }
.ssc-stack > div { display: flex; align-items: center; justify-content: center; }
.ssc-stack-legend { display: flex; flex-wrap: wrap; gap: 8px 16px; margin-top: 12px; font-size: 12px; color: var(--on-surface-variant) !important; }
.ssc-stack-legend span { display: inline-flex; align-items: center; gap: 6px; }
.ssc-stack-legend i { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
[data-testid="stSelectbox"] [data-baseweb="select"] > div { border-radius: 12px; background: var(--surface-lowest) !important; border-color: var(--outline-variant) !important; color: var(--on-surface) !important; }
[data-testid="stSelectbox"] label p { font-size: 12px; font-weight: 600; color: var(--on-surface-variant) !important; }
[data-testid="stExpander"] details { border-radius: 16px; border: 1px solid var(--card-border) !important; background: var(--surface-container) !important; }
[data-testid="stExpander"] summary p { font-size: 14px; font-weight: 500; color: var(--on-surface) !important; }
[data-testid="stAlert"] { border-radius: 16px; }

/* ---- Motion preferences: decorative CSS motion only (the particles are always on) -- */
@media (prefers-reduced-motion: reduce) {
  .ssc-tree-aura, .ssc-tree-aura img, .ssc-cue, .st-key-ssc_hero, .st-key-ssc_test { animation: none !important; }
}
"""


def inject_css() -> None:
    theme_vars = DARK_VARS if get_theme() == "dark" else LIGHT_VARS
    st.markdown(f"<style>:root {{\n{theme_vars}\n}}\n{BASE_CSS}</style>", unsafe_allow_html=True)


# --------------------------------------------------------------------------------------
# Small helpers (clean line-art outline SVGs matching image_a2ae79.png)
# --------------------------------------------------------------------------------------
SVG_ICONS = {
    "eco": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/>'
        '<path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>'
    ),
    "touch_app": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M9 11V6a2 2 0 0 1 4 0v5"/>'
        '<path d="M13 10.5a1.5 1.5 0 0 1 3 0v1.5"/>'
        '<path d="M16 11.5a1.5 1.5 0 0 1 3 0V16a5 5 0 0 1-5 5h-2.5a5 5 0 0 1-4.2-2.3l-2.3-3.5a1.5 1.5 0 0 1 2.2-2L9 15.5"/></svg>'
    ),
    "lock": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="4" y="11" width="16" height="10" rx="2"/>'
        '<path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
    ),
    "schedule": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="9"/>'
        '<path d="M12 7v5l3 2"/></svg>'
    ),
    "verified_user": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 3 4 6.5v5.5c0 5.2 3.4 9.9 8 11 4.6-1.1 8-5.8 8-11V6.5L12 3Z"/>'
        '<path d="m9 12 2 2 4-4"/></svg>'
    ),
    "bedtime": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 3a7.5 7.5 0 1 0 9 9 6 6 0 0 1-9-9Z"/></svg>'
    ),
    "menu_book": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M2 6s3-1.5 6-1.5 4 1.5 4 1.5v13s-1-1.5-4-1.5-6 1.5-6 1.5V6Z"/>'
        '<path d="M22 6s-3-1.5-6-1.5-4 1.5-4 1.5v13s1-1.5 4-1.5 6 1.5 6 1.5V6Z"/></svg>'
    ),
    "payments": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="2" y="5" width="20" height="14" rx="2"/>'
        '<circle cx="12" cy="12" r="2.5"/></svg>'
    ),
    "diversity_3": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="9" cy="9" r="2.5"/><circle cx="16.5" cy="10" r="2"/>'
        '<path d="M4 19a5 5 0 0 1 10 0"/><path d="M14.5 19a4 4 0 0 1 5.5-3.7"/></svg>'
    ),
    "support_agent": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M4 13v-1a8 8 0 0 1 16 0v1"/>'
        '<rect x="2" y="12" width="4" height="6" rx="1.5"/><rect x="18" y="12" width="4" height="6" rx="1.5"/>'
        '<path d="M18 18a4 4 0 0 1-4 2h-2"/></svg>'
    ),
    "trending_down": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/></svg>'
    ),
    "trending_flat": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<line x1="3" y1="12" x2="21" y2="12"/><polyline points="15 6 21 12 15 18"/></svg>'
    ),
    "trending_up": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>'
    ),
    "donut_small": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="8"/><path d="M12 4v8l5.6 5.6"/></svg>'
    ),
    "compare_arrows": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="m7 8-3 3 3 3"/><path d="M4 11h10"/><path d="m17 16 3-3-3-3"/><path d="M20 13H10"/></svg>'
    ),
    "spa": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 20c-4-2-7-6-7-11 4 0 7 2 7 6 0-4 3-6 7-6 0 5-3 9-7 11Z"/></svg>'
    ),
    "dataset": (
        '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="4" y="4" width="6" height="6" rx="1.5"/><rect x="14" y="4" width="6" height="6" rx="1.5"/>'
        '<rect x="4" y="14" width="6" height="6" rx="1.5"/><rect x="14" y="14" width="6" height="6" rx="1.5"/></svg>'
    ),
}


def icon(name: str, size: int = 20) -> str:
    svg = SVG_ICONS.get(name, '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4" fill="currentColor"/></svg>')
    return f'<span class="ssc-icon" style="font-size:{size}px;width:{size}px;height:{size}px" aria-hidden="true">{svg}</span>'


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def card_head(icon_name: str, title: str, subtitle: str = "", warm: bool = False) -> str:
    """Icon circle + title (+ optional subtitle), as used at the top of every card."""
    sub = f'<p class="ssc-label-sm">{esc(subtitle)}</p>' if subtitle else ""
    warm_cls = " warm" if warm else ""
    return (
        f'<div class="ssc-card-head"><span class="ssc-icon-circle{warm_cls}">{icon(icon_name)}</span>'
        f'<div><p class="ssc-headline-md">{esc(title)}</p>{sub}</div></div>'
    )


# --------------------------------------------------------------------------------------
# Tree illustration (same drawing as the design reference)
# --------------------------------------------------------------------------------------
TREE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 140" fill="none">'
    '<ellipse cx="70" cy="124" rx="34" ry="6" fill="#254E3B" fill-opacity="0.16"/>'
    '<path d="M70 122V74" stroke="#5C4033" stroke-width="6.5" stroke-linecap="round"/>'
    '<path d="M70 94L53 81" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round"/>'
    '<path d="M70 86L87 73" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round"/>'
    '<circle cx="48" cy="70" r="24" fill="#3D6652"/><circle cx="92" cy="70" r="24" fill="#2E5A44"/>'
    '<circle cx="70" cy="48" r="29" fill="#254E3B"/><circle cx="57" cy="56" r="19" fill="#4B7A63"/>'
    '<circle cx="83" cy="57" r="18" fill="#36624D"/>'
    '<circle cx="62" cy="39" r="3.8" fill="#B5E2C9"/><circle cx="81" cy="47" r="3.2" fill="#B5E2C9"/>'
    '<circle cx="46" cy="65" r="3.2" fill="#B5E2C9"/><circle cx="93" cy="64" r="3.8" fill="#B5E2C9"/>'
    '<circle cx="71" cy="61" r="2.8" fill="#E9F0EA"/></svg>'
)
TREE_DATA_URI = "data:image/svg+xml;base64," + base64.b64encode(TREE_SVG.encode()).decode()


def tree_html() -> str:
    return (
        '<div class="ssc-tree-aura"><img src="' + TREE_DATA_URI + '" alt=""></div>'
        '<div class="ssc-cue-wrap"><div class="ssc-cue">' + icon("touch_app", 18)
        + "<span>Click the tree to begin your stress check</span></div></div>"
    )


# --------------------------------------------------------------------------------------
# Floating particles: always on in the background, no toggle
# --------------------------------------------------------------------------------------
PARTICLES_JS = """
<script>
(function () {
  function main(win) {
    var doc = win.document;
    if (win.__sscParticles) {
      try {
        win.cancelAnimationFrame(win.__sscParticles.raf);
        win.removeEventListener('resize', win.__sscParticles.onResize);
      } catch (e) {}
      var stale = doc.getElementById('ssc-particles');
      if (stale && stale.parentNode) stale.parentNode.removeChild(stale);
    }
    var canvas = doc.createElement('canvas');
    canvas.id = 'ssc-particles';
    canvas.setAttribute('aria-hidden', 'true');
    canvas.style.cssText = 'position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:0;';
    doc.body.appendChild(canvas);
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(win.devicePixelRatio || 1, 2);
    var w = 0, h = 0;
    function resize() {
      w = win.innerWidth; h = win.innerHeight;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    resize();
    var count = w < 640 ? 24 : 38;
    var particles = [];
    for (var i = 0; i < count; i++) {
      particles.push({
        x: Math.random() * w, y: Math.random() * h,
        r: 2.2 + Math.random() * 4.2,
        dx: (Math.random() - 0.5) * 0.35, dy: -0.22 - Math.random() * 0.38,
        alpha: 0.14 + Math.random() * 0.24,
        isLeaf: Math.random() > 0.55,
        angle: Math.random() * Math.PI * 2, spin: (Math.random() - 0.5) * 0.015
      });
    }
    var state = { raf: 0, onResize: resize };
    win.__sscParticles = state;
    win.addEventListener('resize', resize);
    function frame() {
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < particles.length; i++) {
        var p = particles[i];
        p.x += p.dx; p.y += p.dy; p.angle += p.spin;
        if (p.y < -15) { p.y = h + 15; p.x = Math.random() * w; }
        if (p.x < -15) p.x = w + 15;
        if (p.x > w + 15) p.x = -15;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.angle);
        ctx.fillStyle = 'rgba(111, 207, 151, ' + (p.alpha * 0.85) + ')';
        ctx.beginPath();
        if (p.isLeaf) ctx.ellipse(0, 0, p.r * 1.4, p.r * 0.7, 0, 0, Math.PI * 2);
        else ctx.arc(0, 0, p.r * 0.85, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
      state.raf = win.requestAnimationFrame(frame);
    }
    frame();
    doc.body.classList.add('ssc-js-particles');
  }

  var parentWin;
  try { parentWin = window.parent; void parentWin.document.body; } catch (e) { return; }
  try {
    var tag = parentWin.document.createElement('script');
    tag.textContent = '(' + main.toString() + ')(window);';
    parentWin.document.head.appendChild(tag);
  } catch (e) {
    main(parentWin);
  }
})();
</script>
"""


def _fallback_spores() -> str:
    """A handful of CSS-animated dots in the background, used when JS canvas is inactive."""
    rng = random.Random(7)
    spans = []
    for _ in range(16):
        size = rng.uniform(5, 11)
        leaf = " leaf" if rng.random() > 0.55 else ""
        spans.append(
            f'<span class="ssc-spore{leaf}" style="left:{rng.uniform(0, 98):.1f}%;width:{size * (1.6 if leaf else 1):.1f}px;'
            f'height:{size:.1f}px;animation-duration:{rng.uniform(22, 44):.1f}s;'
            f'animation-delay:-{rng.uniform(0, 40):.1f}s"></span>'
        )
    return "".join(spans)


def render_particles() -> None:
    """Start the ambient floating particles strictly in the background."""
    with st.container(key="ssc_fx"):
        st.markdown(_fallback_spores(), unsafe_allow_html=True)
        try:
            st.iframe(html=PARTICLES_JS, height=1)
        except Exception:
            try:
                from streamlit.components.v1 import html as component_html

                component_html(PARTICLES_JS, height=0)
            except Exception:
                pass


# --------------------------------------------------------------------------------------
# Top navigation bar
# --------------------------------------------------------------------------------------
def render_topnav(pages: list, current) -> None:
    """Frosted top bar: brand on the left, page pills + light/dark icon on the right."""
    theme = get_theme()
    mode_icon = "🌙" if theme == "light" else "☀️"
    mode_help = "Switch to Dark Mode" if theme == "light" else "Switch to Light Mode"

    with st.container(key="topnav"):
        st.markdown(
            '<div class="ssc-brand"><span class="ssc-brand-dot">' + icon("eco", 18) + "</span>"
            '<div class="ssc-brand-text"><span class="ssc-brand-name">Student Stress Check</span>'
            '<span class="ssc-brand-sub">Wellbeing &amp; Reflection Tool</span></div></div>',
            unsafe_allow_html=True,
        )
        with st.container(key="navpills"):
            for page in pages:
                st.page_link(page, label=page.title)
        with st.container(key="theme_toggle"):
            st.button(mode_icon, on_click=toggle_theme, key="ssc_theme_btn", help=mode_help)

    active_bg = "#6FCF97" if theme == "dark" else "#254E3B"
    active_fg = "#0B1F15" if theme == "dark" else "#FFFFFF"
    path = (getattr(current, "url_path", "") or "").strip("/")
    suffix = f"/{path}" if path else "/"
    st.markdown(
        "<style>.st-key-navpills a[data-testid=\"stPageLink-NavLink\"][href$=\"" + suffix + "\"]"
        f"{{background:{active_bg};box-shadow:0 1px 3px rgba(22,29,26,.18)}}"
        ".st-key-navpills a[data-testid=\"stPageLink-NavLink\"][href$=\"" + suffix + "\"] *"
        f"{{color:{active_fg} !important;font-weight:600}}</style>",
        unsafe_allow_html=True,
    )
