import streamlit as st


def render_badges(items, color):

    if not items:
        return

    html = """
    <div style="
        display:flex;
        flex-wrap:wrap;
        gap:8px;
        margin-bottom:15px;
    ">
    """

    for item in items:

        html += (
            f'<span style="'
            f'background:{color};'
            f'color:white;'
            f'padding:8px 16px;'
            f'border-radius:999px;'
            f'font-size:13px;'
            f'font-weight:600;'
            f'display:inline-block;'
            f'white-space:nowrap;'
            f'box-shadow:0 2px 6px rgba(0,0,0,0.25);'
            f'border:1px solid rgba(255,255,255,0.08);'
            f'">{item}</span>'
        )
    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)