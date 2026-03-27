import pandas as pd
from ydata_profiling import ProfileReport
import os
from pathlib import Path

def run_eda(data_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)
    
    print("Generating profiling report...")
    profile = ProfileReport(df, title="Student Performance Profiling Report", explorative=True)
    
    output_path = os.path.join(output_dir, "EDA_Profile_Report.html")
    profile.to_file(output_path)
    print(f"EDA Report successfully saved to {output_path}")

if __name__ == "__main__":
    # Run from root directory
    data_path = Path("artifacts/data/raw/student_performance_updated_1000.csv")
    run_eda(data_path, ".")
