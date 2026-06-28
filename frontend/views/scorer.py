import streamlit as st

from api import analyze_resume
from components.score_display import display_score_cards
from components.badge import render_badges
from components.nlp_card import display_nlp_card
from components.suggestion_card import display_suggestion_card

    
def render():

    st.title("📄 Resume Analyzer")

    if st.button("⬅ Back"):
        st.session_state.current_view = "landing"
        st.rerun()

    st.markdown("---")

    resume_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    job_description = st.text_area(
        "Job Description (Optional)",
        height=200
    )

    analyze_clicked = st.button(
        "🚀 Analyze Resume",
        use_container_width=True,
        type="primary"
    )

    if not analyze_clicked:
        return

    if not resume_file:
        st.error("Please upload a resume.")
        return

    try:

        with st.spinner("Analyzing Resume..."):

            result = analyze_resume(
                resume_file,
                job_description
            )

        st.success("✅ Analysis Complete")

        display_score_cards(result)

        left, right = st.columns([1, 1], gap="large")

        # ---------------- LEFT COLUMN ---------------- #

        with left:

            st.markdown("## ✅ Matched Skills")

            if result["matched_skills"]:
                render_badges(
                    result["matched_skills"],
                    "#22c55e"
                )
                
            else:
                st.info("No matched skills found.")

            st.markdown("## ❌ Missing Skills")

            if result["missing_skills"]:
                render_badges(
                    result["missing_skills"],
                    "#ef4444"
                )
            else:
                st.success("No missing skills detected.")


        # ---------------- RIGHT COLUMN ---------------- #

        with right:

            display_nlp_card(result)


        st.markdown("---")

        display_suggestion_card(result)          

    except Exception as e:

        st.error(
            f"Analysis failed: {e}"
        )