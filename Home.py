import streamlit as st
import pathlib
from streamlit_lottie import st_lottie
import json

def show_home():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');

        body {
            font-family: 'Roboto', sans-serif;
        }

        .block-container {
            padding-top: 3vh !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        div[data-testid="stAppViewContainer"] {
            background-color: #87CEEB;
        }

        section[data-testid="stSidebar"] {
            background-color: #0b2341 !important;
            border-right: 2px solid #3a506b;
        }

        section[data-testid="stSidebar"] * {
            color: #d1b7e4 !important;
        }

        section[data-testid="stSidebar"] a:hover {
            color: #a5e8af !important;
            font-weight: bold;
            transition: color 0.3s ease;
        }

        h1, h2, h3, h4, h5, h6 {
            font-weight: bold;
            color: #0b2341 !important;
        }

        .main-heading {
            color: #022646 !important;
            font-size: 3rem;
            text-align: left;
            font-weight: bold;
            margin-bottom: 1rem;
        }

        .home-content {
            padding: 1rem;
        }

        .card-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
            margin-top: 2rem;
        }

        .feature-card {
            background-color: #0b2341;
            padding: 2rem;
            border-radius: 12px;
            text-align: left;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2), 0 1px 3px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .feature-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 15px rgba(0, 0, 0, 0.3), 0 4px 6px rgba(0, 0, 0, 0.2);
        }

        .card-title {
            color: #00f5c9 !important;
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }

        .card-text {
            color: rgb(225, 225, 225);
            font-size: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="home-content">', unsafe_allow_html=True)
    st.markdown("<h1 class='main-heading'>Global Holidays & Travel Trends</h1>", unsafe_allow_html=True)

    st.markdown("""
        <p style='font-size:1.1rem; color:#1a1a1a; font-family:Arial;'>
        This interactive platform helps you explore how holidays, seasons, and global travel patterns are connected. Whether you're a travel enthusiast, analyst, or just curious, this hub brings clarity to global rhythms.
        This hub is designed to empower your curiosity: from uncovering the most scenic off-season destinations to analyzing global tourism shifts in response to events, it’s your gateway to smarter travel decisions and deeper understanding of worldwide travel dynamics.
        </p>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="card-container">
            <div class="feature-card">
                <h3 class="card-title">Holidays Overview</h3>
                <p class="card-text">Browse holidays by country and month to understand seasonal patterns.</p>
            </div>
            <div class="feature-card">
                <h3 class="card-title">Travel & Tourism</h3>
                <p class="card-text">Visualize how tourism demand shifts throughout the year globally.</p>
            </div>
            <div class="feature-card">
                <h3 class="card-title">Datasets & Insights</h3>
                <p class="card-text">Access raw datasets and curated statistics for deeper analysis.</p>
            </div>
            <div class="feature-card">
                <h3 class="card-title">Dashboard Analytics</h3>
                <p class="card-text">Explore dynamic Power BI dashboards for real-time travel insights.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

show_home()