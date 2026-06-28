import streamlit as st
from textwrap import dedent
from components.badge import render_badges

def score_status(score):
    if score >= 80:
        return "🟢 Excellent Resume"

    elif score >= 60:
        return "🟡 Good Resume"

    elif score >= 40:
        return "🟠 Average Resume"

    return "🔴 Needs Improvement"


def render_progress_metric(title, score):

    col1, col2 = st.columns([4,1])

    with col1:
        st.markdown(f"**{title}**")

    with col2:
        st.markdown(
            f"<div style='text-align:right'><b>{score:.0f}%</b></div>",
            unsafe_allow_html=True
        )

    st.progress(score / 100)


def display_score_cards(result):

    ats = result["ats_score"]

    st.markdown("# 🎯 ATS Score")

    st.markdown(
        dedent(f"""
    <div style="
        background:#1E1E1E;
        padding:35px;
        border-radius:18px;
        border:1px solid #333;
        text-align:center;
        margin-bottom:25px;
    ">

    <h1 style="font-size:64px;margin-bottom:8px;">
    {ats:.2f}%
    </h1>

    <div style="
        background:#2A2A2A;
        height:12px;
        border-radius:8px;
        overflow:hidden;
        margin-top:25px;
        margin-bottom:25px;
    ">

    <div style="
        width:{ats}%;
        height:100%;
        background:#4CAF50;
    "></div>

    </div>

    <h3>{score_status(ats)}</h3>

    </div>
    """),
        unsafe_allow_html=True,
    )

    st.markdown("## 📊 Score Breakdown")

    render_progress_metric(
        "Skill Match",
        result["skill_match_score"]
    )

    render_progress_metric(
        "Completeness",
        result["completeness_score"]
    )

    render_progress_metric(
        "Length",
        result["length_score"]
    )

    if "action_verb_score" in result:

        render_progress_metric(
            "Action Verb Score",
            result["action_verb_score"]
        )

    if "resume_structure_score" in result:

        render_progress_metric(
            "Resume Structure",
            result["resume_structure_score"]
        )