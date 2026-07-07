import streamlit as st
import pathlib
import firebase_admin
from firebase_admin import credentials, firestore

def require_login():
    if "user" not in st.session_state or st.session_state.user is None:
        st.warning("⚠️ Please login to access this page.")
        st.stop()

# Initialize Firebase only once
if not firebase_admin._apps:
    cred = credentials.Certificate(r"C:\Users\hi\Desktop\dash\holidays-travel-5125492dd511.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

def show():
    st.title("_Sign Up_")

    name = st.text_input("", placeholder="Enter your full name")
    email = st.text_input("", placeholder="Enter your email")
    password = st.text_input("", placeholder="Enter a password", type="password")
    confirm_password = st.text_input("", placeholder="Re-enter your password", type="password")

    def styled_message(message, bg_color):
        st.markdown(
            f"""
            <div style='color: white; background-color:{bg_color}; padding: 10px 16px; border-radius: 8px;
                        font-size: 1.0rem; font-weight: bold; font-family: "Calbri", sans-serif;'>
                {message}
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("Sign Up"):
        if not name or not email or not password or not confirm_password:
            styled_message("Please fill in all fields", "#f0cb90")  # dark orange
        elif password != confirm_password:
            styled_message("Passwords do not match", "#eca19f")  # dark red
        else:
            user_ref = db.collection("users").document(email)
            if user_ref.get().exists:
                styled_message("Email already registered. Please login.", "#eca19f")  # dark red
            else:
                user_ref.set({
                    "name": name,
                    "email": email,
                    "password": password
                })
                styled_message(f"Account created successfully for {name}", "#a5e8af")  # dark green
                st.session_state.page = "login"

    if st.button("Back"):
        st.session_state.page = "home"