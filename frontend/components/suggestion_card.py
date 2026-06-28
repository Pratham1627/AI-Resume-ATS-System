import streamlit as st
from components.badge import render_badges


def display_suggestion_card(result):

    st.markdown("## 💡 Suggestions")

    suggestions = result.get("suggestions", [])

    if not suggestions:
        st.info("No suggestions available.")
        return

    for suggestion in suggestions:

        st.info(f"💡 {suggestion}")