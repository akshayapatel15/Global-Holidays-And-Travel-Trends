import streamlit as st
import pathlib
import firebase_admin
from firebase_admin import credentials, firestore

if not firebase_admin._apps:
    cred = credentials.Certificate(r"C:\Users\hi\Desktop\dash\holidays-travel-5125492dd511.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

def show():
    st.title("_Login_")

    email = st.text_input("", placeholder="Enter your email")
    password = st.text_input("", placeholder="Enter your password", type="password")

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

    if st.button("Login"):
        if email and password:
            users_ref = db.collection("users").document(email)
            user = users_ref.get()

            if user.exists:
                user_data = user.to_dict()
                if user_data["password"] == password:
                    styled_message(f"Welcome back {user_data['name']}", "#81ce8b")
                    st.session_state.user = email
                    st.session_state.page = "profile"
                else:
                    styled_message("Incorrect password", "#eca19f")
            else:
                styled_message("⚠️ User not found. Please sign up first.", "#eca19f")
        else:
            styled_message("⚠️ Please enter both email and password", "#f0cb90")

    if st.button("Back"):
        st.session_state.page = "home"