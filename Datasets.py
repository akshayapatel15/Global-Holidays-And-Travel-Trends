import pandas as pd
import streamlit as st
import os
import pathlib

def show_datasets():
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

        .datasets-title {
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

    file_path = r"E:\INFY\Cleaned_datasets\Datasheets.xlsx"

    if not os.path.exists(file_path):
        st.error(f"File not found: {file_path}")
    else:
        dfs = pd.read_excel(file_path, sheet_name=None)

        if not dfs:
            st.warning("No sheets found in the Excel file.")
        else:
            for sheet_name, df in dfs.items():
                st.subheader(f"Sheet: {sheet_name}")
                st.dataframe(df)

show_datasets()