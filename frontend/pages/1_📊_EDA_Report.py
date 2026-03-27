import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import os
import sys

st.set_page_config(page_title="EDA Report", page_icon="📊", layout="wide")
st.title("📊 Exploratory Data Analysis")

# Path could be either in root or in artifacts/ depending on run_eda.py execution
report_path = Path("EDA_Profile_Report.html")

if report_path.exists():
    with open(report_path, "r", encoding='utf-8') as f:
        html_data = f.read()
    components.html(html_data, height=800, scrolling=True)
else:
    st.warning("EDA Report not found. Please run the EDA script (`research/run_eda.py`) first.")
    
    if st.button("Generate EDA Report"):
        with st.spinner("Generating Report..."):
            python_exe = os.path.join(os.path.dirname(sys.executable), 'python.exe')
            os.system(f'"{python_exe}" research/run_eda.py')
            st.rerun()
