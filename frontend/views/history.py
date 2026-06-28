import streamlit as st
import pandas as pd

from api import (
    get_history,
    delete_history,
    delete_all_history
)
from datetime import datetime
from zoneinfo import ZoneInfo

def stats_card(icon, value, title, color):

    with st.container(border=True):

        st.markdown(
            f"""
<div style="text-align:center;padding:18px;">

<div style="font-size:34px;">
{icon}
</div>

<div style="
font-size:38px;
font-weight:700;
color:{color};
margin-top:8px;
">
{value}
</div>

<div style="
font-size:15px;
color:gray;
margin-top:6px;
">
{title}
</div>

</div>
""",
            unsafe_allow_html=True
        )
        

def history_card(item):

    score = item["ats_score"]

    created_at = datetime.fromisoformat(
        item["created_at"].replace("Z", "+00:00")
    ).astimezone(
        ZoneInfo("Asia/Kolkata")
    )

    formatted_date = created_at.strftime(
        "%d %b %Y • %I:%M %p"
    )

    if score >= 80:
        score_color = "#22c55e"
        score_status = "🟢 Excellent"

    elif score >= 60:
        score_color = "#eab308"
        score_status = "🟡 Good"

    else:
        score_color = "#ef4444"
        score_status = "🔴 Needs Improvement"

    with st.container(border=True):

        st.subheader(f"📄 {item['resume_name']}")

        left, right = st.columns([4,1])

        with left:

            st.markdown(
                f"**🟢 ATS Score:** {score:.2f}"
            )

            st.markdown(
                f"**📊 Match Rate:** {round(item.get('match_percentage') or 0,1)}%"
            )

            st.markdown(
                f"**✅ Matched Skills:** {len(item.get('matched_skills') or [])}"
            )

            st.markdown(
                f"**❌ Missing Skills:** {len(item.get('missing_skills') or [])}"
            )

            st.caption(
                f"🕒 {formatted_date}"
            )

        with right:

            st.markdown(
                f"""
<div style="
text-align:center;
font-size:40px;
font-weight:bold;
color:{score_color};
">
{score:.1f}
</div>
""",
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
<div style="
text-align:center;
font-weight:600;
color:{score_color};
">
{score_status}
</div>
""",
                unsafe_allow_html=True
            )

        b1,b2,_ = st.columns([1,1,4])

        with b1:

            if st.button(
                "👁 View Report",
                key=f"view_{item['id']}",
                use_container_width=True
            ):
                st.session_state["selected_analysis"] = item
                st.rerun()

        with b2:

            if st.button(
                "🗑 Delete",
                key=f"delete_{item['id']}",
                use_container_width=True
            ):
                delete_history(item["id"])
                st.success("Deleted successfully")
                st.rerun()

def render():
    
    # st.markdown("""
    # <style>

    # /* Hide "Press Enter to submit form" */
    # [data-testid="stForm"] small {
    #     display: none;
    # }

    # /* Search input */
    # .stTextInput input {
    #     border: 1px solid #374151 !important;
    #     border-radius: 10px !important;
    # }

    # /* Focus effect */
    # .stTextInput input:focus {
    #     border: 1px solid #6366F1 !important;
    #     box-shadow: 0 0 8px rgba(99, 102, 241, 0.5) !important;
    # }

    # </style>
    # """, unsafe_allow_html=True)

    st.title("📜 Analysis History")

    if st.button("⬅ Back"):
        st.session_state.current_view = "landing"
        st.rerun()

    st.markdown("---")
    
    col1, col2 = st.columns([4, 1])

    with col1:
        search = st.text_input(
            "",
            placeholder="🔍 Search resume name...",
            label_visibility="collapsed",
            key="search_box"
        )

    with col2:
        search_clicked = st.button(
            "Search",
            use_container_width=True
        )
        
    min_score = st.slider(
        "🎯 Minimum ATS Score",
        0,
        100,
        0,
        key="score_filter"
    )
        
    try:
        history = get_history()

    except Exception as e:
        st.error(f"Failed to load history: {e}")
        return
    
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
    
    st.markdown("## 📊 History Statistics")

    c1, c2, c3 = st.columns(3)

    with c1:
        stats_card(
            "📄",
            total_analyses,
            "Total Analyses",
            "#60a5fa"
        )

    with c2:
        stats_card(
            "🏆",
            highest_score,
            "Highest ATS Score",
            "#22c55e"
        )

    with c3:
        stats_card(
            "📈",
            average_score,
            "Average ATS Score",
            "#f59e0b"
        )

    st.divider()   

    if not history:
        st.info("No analyses found.")
        return
    
    filtered_history = [
        item
        for item in history
        if (
            search.lower()
            in item["resume_name"].lower()
            and item["ats_score"] >= min_score
        )
    ]
    
    st.info(
        f"Showing {len(filtered_history)} result(s)"
    )
    
    if not filtered_history:
        st.warning(
            """
            🔍 No analyses match your search.

            Try:
            • Clearing the search box
            • Lowering the minimum ATS score
            """
        )
        return
    
    export_data = []

    for item in filtered_history:

        history_card(item)

    df = pd.DataFrame(export_data)
    
    csv = df.to_csv(index=False).encode("utf-8")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Export CSV",
            data=csv,
            file_name="ats_analysis_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:

        if st.button(
            "🗑 Delete All History",
            use_container_width=True,
            type="secondary"
        ):
            st.session_state["confirm_delete_all"] = True
    
    if st.session_state.get("confirm_delete_all", False):

        st.warning(
            "⚠ This will permanently delete ALL analysis history."
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "❌ Cancel",
                use_container_width=True
            ):
                st.session_state["confirm_delete_all"] = False
                st.rerun()

        with col2:
            if st.button(
                "✅ Yes, Delete Everything",
                use_container_width=True,
                type="primary"
            ):

                delete_all_history()

                st.session_state["confirm_delete_all"] = False

                st.success(
                    "🎉 All history deleted successfully."
                )

                st.rerun()
    
    # for item in filtered_history:

    #     with st.container():

    #         score = item["ats_score"]

    #         created_at = datetime.fromisoformat(
    #             item["created_at"].replace("Z", "+00:00")
    #         )

    #         created_at = created_at.astimezone(
    #             ZoneInfo("Asia/Kolkata")
    #         )

    #         formatted_date = created_at.strftime(
    #             "%d %b %Y • %I:%M %p"
    #         )

    #         if score >= 80:
    #             score_color = "#22c55e"
    #             score_status = "🟢 Excellent"

    #         elif score >= 60:
    #             score_color = "#eab308"
    #             score_status = "🟡 Good"

    #         else:
    #             score_color = "#ef4444"
    #             score_status = "🔴 Needs Improvement"

    #         st.subheader(f"📄 {item['resume_name']}")

    #         c1, c2 = st.columns([3, 1])

    #         with c1:

    #             st.markdown(f"**🟢 ATS Score:** {score:.2f}")

    #             st.markdown(
    #                 f"**📊 Match Rate:** {round(item.get('match_percentage') or 0,1)}%"
    #             )

    #             st.markdown(
    #                 f"**✅ Matched Skills:** {len(item.get('matched_skills') or [])}"
    #             )

    #             st.markdown(
    #                 f"**❌ Missing Skills:** {len(item.get('missing_skills') or [])}"
    #             )

    #         with c2:

    #             st.markdown(
    #                 f"""
    #     <div style="
    #     text-align:center;
    #     font-size:34px;
    #     font-weight:bold;
    #     color:{score_color};
    #     ">
    #     {score:.1f}
    #     </div>
    #     """,
    #                 unsafe_allow_html=True
    #             )

    #             st.markdown(
    #                 f"<div style='text-align:center'>{score_status}</div>",
    #                 unsafe_allow_html=True
    #             )

    #         st.caption(f"🕒 {formatted_date}")

    #         b1, b2, _ = st.columns([1,1,4])

    #         with b1:

    #             if st.button(
    #                 "👁 View",
    #                 key=f"view_{item['id']}"
    #             ):
    #                 st.session_state["selected_analysis"] = item
    #                 st.rerun()

    #         with b2:

    #             if st.button(
    #                 "🗑 Delete",
    #                 key=f"delete_{item['id']}"
    #             ):
    #                 delete_history(item["id"])
    #                 st.success("Deleted successfully")
    #                 st.rerun()

    #     st.markdown("")

    analysis = st.session_state.get("selected_analysis")

    if analysis is not None:

        st.markdown("---")
        st.markdown("## 📄 Analysis Details")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "ATS Score",
                analysis.get("ats_score", 0)
            )

        with col2:
            st.metric(
                "Missing Skills",
                len(analysis.get("missing_skills", []))
            )

        with col3:
            st.metric(
                "Match Percentage",
                analysis.get("match_percentage", 0)
            )

        st.write(
            f"📄 Resume: {analysis.get('resume_name', 'Unknown')}"
        )

        st.markdown("### ✅ Matched Skills")

        if analysis.get("matched_skills", []):
            st.write(", ".join(analysis.get("matched_skills", [])))
        else:
            st.info("No matched skills found.")

        st.markdown("### ❌ Missing Skills")

        if analysis.get("missing_skills", []):
            st.write(", ".join(analysis.get("missing_skills", [])))
        else:
            st.success("No missing skills.")

        st.markdown("### 💡 Suggestions")

        if analysis.get("suggestions", []):
            for suggestion in analysis.get("suggestions", []):
                st.write(f"• {suggestion}")
        else:
            st.info("No suggestions available.")