import streamlit as st
from components.badge import render_badges


def metric_card(title, value, color):

    st.markdown(
        f"""
<div style="
background:#1E1E1E;
border-left:6px solid {color};
border-radius:12px;
padding:18px;
text-align:center;
margin-bottom:12px;
box-shadow:0 2px 8px rgba(0,0,0,.25);
">

<div style="
font-size:14px;
color:#BBBBBB;
font-weight:600;
">
{title}
</div>

<div style="
font-size:36px;
font-weight:bold;
color:white;
margin-top:10px;
">
{value}%
</div>

</div>
""",
        unsafe_allow_html=True,
    )


def display_nlp_card(result):

    st.markdown("## 🧠 AI Resume Insights")

    col1, col2 = st.columns(2)

    with col1:
        metric_card(
            "💪 Action Verbs",
            result["action_verb_score"],
            "#22c55e"
        )

    with col2:
        metric_card(
            "📄 Structure",
            result["resume_structure_score"],
            "#3b82f6"
        )

    st.markdown("### ✅ Sections Found")

    render_badges(
        result["found_sections"],
        "#22c55e"
    )

    if result["missing_sections"]:

        st.markdown("### ❌ Missing Sections")

        render_badges(
            result["missing_sections"],
            "#ef4444"
        )

    st.markdown("### 🏆 Strong Action Verbs")

    render_badges(
        result["action_verbs"][:6],
        "#3b82f6"
    )

    st.markdown("### ⚠ Weak Verb Suggestions")

    if result["weak_verb_suggestions"]:

        for item in result["weak_verb_suggestions"]:

            st.warning(
                f"🔄 Replace '{item['replace']}' with '{item['with']}'"
            )

    else:

        st.success("✅ No weak verbs found.")