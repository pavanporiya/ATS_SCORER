"""
ATS Scorer — Streamlit Frontend Entry Point.

Run with:
    streamlit run frontend/app.py
"""

import streamlit as st

# ── Page Configuration ───────────────────────────────────────────────────────

st.set_page_config(
    page_title="ATS Scorer — AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ──────────────────────────────────────────────────────────────────

with st.sidebar:
    st.title("📄 ATS Scorer")
    st.markdown("---")
    st.markdown("**AI-Powered Resume Analyzer**")
    st.markdown(
        "Upload your resume and get an ATS compatibility score "
        "with actionable improvement suggestions."
    )
    st.markdown("---")
    st.caption("v0.1.0 • Built with Streamlit + FastAPI")

# ── Main Content ─────────────────────────────────────────────────────────────

st.title("🎯 AI Resume Analyzer")
st.markdown(
    "Welcome to **ATS Scorer** — your AI-powered resume analysis tool. "
    "Get started by uploading your resume in the sidebar."
)

st.info("🚧 This application is under active development. Features coming soon!")

# TODO: Resume upload widget
# TODO: Job description input
# TODO: Analysis results display
# TODO: Score visualization
