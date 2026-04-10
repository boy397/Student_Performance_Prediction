import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import os
import sys
import subprocess

st.set_page_config(page_title="EDA Report", page_icon="📊", layout="wide")
st.title("📊 Exploratory Data Analysis")

# Identify project root (parent directory of frontend)
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

# Path could be either in root or in artifacts/ depending on run_eda.py execution
report_path = ROOT_DIR / "EDA_Profile_Report.html"

if report_path.exists():
    with open(report_path, "r", encoding='utf-8') as f:
        html_data = f.read()
    components.html(html_data, height=800, scrolling=True)
else:
    st.warning("EDA Report not found. Please run the EDA script (`research/run_eda.py`) first.")
    
    if st.button("Generate EDA Report"):
        with st.spinner("Generating Report..."):
            python_exe = sys.executable
            # Run the research/run_eda.py script with the ROOT_DIR as the working directory
            result = subprocess.run(
                [python_exe, "research/run_eda.py"],
                cwd=ROOT_DIR,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                st.success("Report generated successfully!")
                st.rerun()
            else:
                st.error("Failed to generate report.")
                st.code(result.stdout + "\n" + result.stderr)

