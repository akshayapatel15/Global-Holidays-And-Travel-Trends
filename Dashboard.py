import streamlit as st
import streamlit.components.v1 as components
import pathlib

def show_dashboard():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Constantia&display=swap');

        div[data-testid="stAppViewContainer"] {
            background-color: #87CEEB !important;
        }

        section[data-testid="stSidebar"] {
            background-color: #0b2341 !important;
        }

        section[data-testid="stSidebar"] * {
            color: rgb(231, 218, 200) !important;
        }

        section[data-testid="stSidebar"] a:hover {
            color: #a5e8af !important;
        }

        .block-container {
            padding-top: 10vh !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        .dashboard-title {
            font-family: 'Constantia', serif;
            font-size: 2.8rem;
            color: #022646!important;
            font-weight: bold;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    email = st.session_state.get("user")

    if not email:
        st.warning("⚠️ No user logged in. Please log in first.")
        st.session_state.page = "login"
        return

    st.set_page_config(layout="wide")

    st.markdown(
        "<h1 class='dashboard-title'>Global Holidays And Travel Trends Dashboard</h1>",
        unsafe_allow_html=True
    )

    components.html(
        """
        <iframe 
            title="finaldashboard" 
            width="100%" 
            height="600" 
            src="https://app.powerbi.com/view?r=eyJrIjoiNGQ5OWMxNDgtMmNiYi00OGViLWEzZDItMDkxNzRiZGUyOGRmIiwidCI6ImJlMzk3OThmLTU3Y2QtNDhmMC05Y2RiLTM5NjI5MTg4ZjE2ZCJ9" 
            frameborder="0" 
            allowFullScreen="true">
        </iframe>
        """,
        height=600,
    )

show_dashboard()