import streamlit as st
from textwrap import dedent


def render_skill_chips(title, skills, color):

    if not skills:
        return

    st.markdown(f"### {title}")

    html = ""

    for skill in skills:

        html += f"""
        <span style="
            display:inline-block;
            background:{color};
            color:white;
            padding:8px 14px;
            margin:6px;
            border-radius:20px;
            font-size:15px;
            font-weight:600;
        ">
            {skill}
        </span>
        """

    st.markdown(
        dedent(html),
        unsafe_allow_html=True
    )