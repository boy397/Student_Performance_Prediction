import sys
import subprocess
import streamlit as st
import pandas as pd
from pathlib import Path
import os

st.set_page_config(page_title="Data Pipeline", page_icon="⚙️", layout="wide")
st.title("⚙️ Data Pipeline Configuration & Execution")

# Identify project root (parent directory of frontend)
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

st.write("Trigger the main data ingestion and transformation pipeline.")

if st.button("🚀 Run Pipeline"):
    with st.spinner("Executing Data Pipeline..."):
        python_exe = sys.executable
        result = subprocess.run(
            [python_exe, 'src/performance_pred/pipeline/stage_01_data_pipeline.py'],
            cwd=ROOT_DIR,
            capture_output=True, text=True
        )
        if result.returncode == 0:
            st.success("Pipeline executed successfully!")
            with st.expander("Show Logs"):
                st.code(result.stdout)
        else:
            st.error("Pipeline execution failed.")
            st.code(result.stdout + "\n" + result.stderr)
            
st.markdown("---")
st.subheader("Preview Processed Data")

train_path = ROOT_DIR / "artifacts/data/processed/train.csv"
test_path = ROOT_DIR / "artifacts/data/processed/test.csv"

col1, col2 = st.columns(2)

with col1:
    if train_path.exists():
        st.write(f"**Train Data** ({train_path.stat().st_size / 1024:.1f} KB)")
        df_train = pd.read_csv(train_path)
        st.dataframe(df_train.head())
    else:
        st.info("Train data not found.")

with col2:
    if test_path.exists():
        st.write(f"**Test Data** ({test_path.stat().st_size / 1024:.1f} KB)")
        df_test = pd.read_csv(test_path)
        st.dataframe(df_test.head())
    else:
        st.info("Test data not found.")

