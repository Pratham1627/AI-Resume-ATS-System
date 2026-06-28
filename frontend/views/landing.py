import streamlit as st

from api import get_history

def feature_card(icon, title, subtitle):

    with st.container(border=True):

        st.markdown(f"### {icon} {title}")

        st.caption(subtitle)

def stat_card(icon, value, title):

    with st.container(border=True):

        st.markdown(f"# {icon}")

        st.markdown(
            f"<h1 style='text-align:center'>{value}</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<p style='text-align:center'>{title}</p>",
            unsafe_allow_html=True
        )


def render():
    # ===================================================
    # HERO
    # ===================================================

    left, right = st.columns([3, 2], gap="large")

    with left:

        st.markdown("# 🎯 AI Resume ATS Analyzer")

        st.markdown("""
    ### Beat Applicant Tracking Systems with AI

    AI-powered ATS scoring, Resume Analysis,
    NLP Insights and Job Description Matching.
    """)

        st.write(
            """
    Analyze your resume in seconds, discover missing skills,
    improve ATS compatibility, and receive personalized
    recommendations for better interview opportunities.
    """
        )

        st.write("")

        b1, b2 = st.columns([1, 1])

        with b1:

            if st.button(
                "🚀 Analyze Resume",
                use_container_width=True,
                type="primary"
            ):
                st.session_state.current_view = "scorer"
                st.rerun()

        with b2:

            if st.button(
                "📜 View History",
                use_container_width=True
            ):
                st.session_state.current_view = "history"
                st.rerun()

    with right:

        st.markdown("## 🚀 AI Resume Insights")

        feature_card(
            "🎯",
            "ATS Scoring",
            "Smart ATS compatibility & skill matching."
        )

        feature_card(
            "🧠",
            "NLP Analysis",
            "Resume structure, action verbs & sections."
        )

        feature_card(
            "💡",
            "AI Suggestions",
            "Actionable recommendations to improve your resume."
        )

    st.divider()
    
    st.markdown("## ⭐ Why Choose This Platform?")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("### 🎯 ATS Scoring")

            st.caption(
                "Analyze resumes using ATS-inspired scoring and identify missing keywords."
            )

        with st.container(border=True):

            st.markdown("### 📄 Job Description Matching")

            st.caption(
                "Compare resumes against job descriptions to improve relevance."
            )

    with col2:

        with st.container(border=True):

            st.markdown("### 🧠 NLP Resume Analysis")

            st.caption(
                "Detect sections, action verbs, resume structure and writing quality."
            )

        with st.container(border=True):

            st.markdown("### 📜 Analysis History")

            st.caption(
                "Search, export, and manage all previous ATS analyses."
            )

    st.divider()   
                
    try:
        history = get_history()

        total_analyses = len(history)

        if total_analyses > 0:
            highest_score = max(
                item["ats_score"]
                for item in history
            )

            average_score = round(
                sum(
                    item["ats_score"]
                    for item in history
                ) / total_analyses,
                2
            )
        else:
            highest_score = 0
            average_score = 0

        recent_analyses = history[:3]

    except Exception:

        total_analyses = 0
        highest_score = 0
        average_score = 0
        recent_analyses = []
    
    st.markdown("## 📈 Platform Overview")
    
    col1, col2, col3 = st.columns(3)

    with col1:
        stat_card(
            "📄",
            total_analyses,
            "Total Analyses"
        )

    with col2:
        stat_card(
            "🏆",
            highest_score,
            "Highest ATS Score"
        )

    with col3:
        stat_card(
            "📈",
            average_score,
            "Average ATS Score"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)    
    
    st.markdown("## ⚙️ How It Works")

    col1, col2, col3 = st.columns(3, gap="large")

    steps = [
        (
            "📄",
            "Upload Resume",
            "Upload your resume in PDF or DOCX format."
        ),
        (
            "🤖",
            "AI Analysis",
            "ATS scoring, NLP analysis and skill matching are performed."
        ),
        (
            "📊",
            "Detailed Report",
            "Receive ATS score, missing skills and personalized suggestions."
        )
    ]

    for col, (icon, title, desc) in zip([col1, col2, col3], steps):

        with col:

            with st.container(border=True):

                st.markdown(
                    f"""
    <h1 style="text-align:center;">{icon}</h1>
    <h3 style="text-align:center;">{title}</h3>
    <p style="text-align:center;color:gray;">
    {desc}
    </p>
    """,
                    unsafe_allow_html=True
                )
    
    st.markdown("<br>", unsafe_allow_html=True)