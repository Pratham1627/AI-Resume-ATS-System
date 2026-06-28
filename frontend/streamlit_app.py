import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="ATS Resume Scorer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from views.landing import render as render_landing
from views.scorer import render as render_scorer
from views.history import render as render_history

def load_css():

    css_path = Path(__file__).parent / "assets" / "styles.css"

    with open(css_path) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

def main():
    
    load_css()

    if "current_view" not in st.session_state:
        st.session_state.current_view = "landing"

    if "selected_analysis" not in st.session_state:
        st.session_state.selected_analysis = None

    if "confirm_delete_all" not in st.session_state:
        st.session_state.confirm_delete_all = False

    # st.write("Current View =", st.session_state.current_view)

    if st.session_state.current_view == "landing":
        render_landing()

    elif st.session_state.current_view == "scorer":
        render_scorer()
    
    elif st.session_state.current_view == "history":
        render_history()    


if __name__ == "__main__":
    main()