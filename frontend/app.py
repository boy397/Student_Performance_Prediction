import streamlit as st

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Prediction Dashboard")

st.markdown("""
Welcome to the Student Performance Prediction Project!

Navigate using the sidebar to:
- **📊 EDA Report**: View the Exploratory Data Analysis profiling report.
- **⚙️ Data Pipeline**: Run the data ingestion and transformation pipeline natively.

This frontend natively connects all Python scripts from your backend.
""")
