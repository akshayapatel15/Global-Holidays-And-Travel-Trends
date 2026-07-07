import streamlit as st
import base64
import pathlib
from userpages import login, signup
from streamlit_option_menu import option_menu

def set_background(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-attachment: fixed;
        }}
        .block-container {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding-top: 30vh;
        }}
        .stButton > button {{
            background-color: #0f0f10;
            color: #d5e8f7;
            border: none;
            padding: 0.75em 1.5em;
            font-size: 1.2em;
            font-weight: bold;
            border-radius: 8px;
            margin: 0.5em;
            box-shadow: 2px 2px 6px rgba(0,0,0,0.2);
            transition: 0.3s ease;
        }}
        .stButton > button:hover {{
            background-color: rgba(0, 0, 0, 0);
            color: white;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_background("C:/Users/hi/Desktop/dash/welcomepage.png")

if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'user' not in st.session_state:
    st.session_state.user = None

with st.sidebar:
    selected = option_menu(
        menu_title="",
        options=["Welcome", "Home", "Dashboard", "Datasets", "Feedback", "Profile"],
        icons=["stars", "house", "bar-chart", "table", "chat", "graph-up", "person-circle"],
        menu_icon="cast",
        default_index=0,
        orientation="vertical"
    )

if selected == "Welcome":
    if st.session_state.page == 'home':
        st.markdown(
            """
            <link href="https://fonts.googleapis.com/css2?family=Pacifico&display=swap" rel="stylesheet">
            <h1 style="
                font-family: 'Pacifico', cursive;
                color: black;
                text-align: center;
                font-size: 60px;
                letter-spacing: 1.5px;
            ">
                Your Travel Compass
            </h1>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Login", key="home_login_btn"):
                    st.session_state.page = 'login'
            with c2:
                if st.button("Sign Up", key="home_signup_btn"):
                    st.session_state.page = 'signup'

    elif st.session_state.page == 'login':
        login.show()
    elif st.session_state.page == 'signup':
        signup.show()

elif selected == "Home":
    from Home import show_home
    show_home()

elif selected == "Dashboard":
    from Dashboard import show_dashboard
    show_dashboard()

elif selected == "Datasets":
    from Datasets import show_datasets
    show_datasets()

elif selected == "Feedback":
    from Feedback import show_feedback
    show_feedback()

elif selected == "Profile":
    from Profile import show_profile
    show_profile()