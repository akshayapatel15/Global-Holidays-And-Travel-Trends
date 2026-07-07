import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore
import pathlib
from streamlit_lottie import st_lottie
import requests

def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

def show_feedback():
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

        .feedback-title {
            font-family: 'Constantia', serif;
            font-size: 2.8rem;
            color: #022646 !important;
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

    css_path = pathlib.Path(r"C:\Users\hi\Desktop\dash\styles.css")

    if css_path.exists():
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    lottie_url = "https://assets8.lottiefiles.com/packages/lf20_hp09atmh.json"
    animation = load_lottieurl(lottie_url)

    if animation:
        st.markdown('<div class="lottie-container">', unsafe_allow_html=True)
        st_lottie(animation, height=220, key="feedback_anim")
        st.markdown('</div>', unsafe_allow_html=True)

    if not firebase_admin._apps:
        cred = credentials.Certificate(r"C:\Users\hi\Desktop\dash\holidays-travel-5125492dd511.json")
        firebase_admin.initialize_app(cred)

    db = firestore.client()

    def styled_message(message, bg_color):
        st.markdown(
            f"""
            <div style='color: white; background-color:{bg_color}; padding: 10px 16px; border-radius: 8px;
                        font-size: 1.0rem; font-weight: bold; font-family: "Calibri", sans-serif;'>
                {message}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div class='feedback-title'>We value your feedback!</div>", unsafe_allow_html=True)

    st.markdown(
        "<p style='font-size:1.3rem; color:#022646; font-family:Constantia; font-weight:600;'>"
        "Please rate your experience and leave your comments below."
        "</p>",
        unsafe_allow_html=True
    )

    sentiment = ["One", "Two", "Three", "Four", "Five"]
    select = st.feedback("stars")

    if select is not None:
        styled_message(f"You have selected: {sentiment[select]}", "#022646")

    comment = st.text_area("", placeholder="Write your feedback here...")

    if st.button("Submit"):
        if select is None:
            styled_message("⚠️ Please select a rating", "#cd963d")
        else:
            feedback_ref = db.collection("feedback").document()
            feedback_ref.set({
                "user": st.session_state.get("user", "Anonymous"),
                "rating": sentiment[select],
                "comment": comment
            })
            styled_message("🎉 Thank You For Your Feedback!", "#075611")

show_feedback()