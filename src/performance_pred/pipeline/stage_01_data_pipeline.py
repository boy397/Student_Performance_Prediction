import sys
import os
from pathlib import Path

# Add root folder to sys.path BEFORE importing from src
sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.performance_pred.components.data_ingestion import DataIngestion
from src.performance_pred.components.data_transformation import DataTransformation

def main():
    raw_data_path = "artifacts/data/raw/student_performance_updated_1000.csv"
    processed_output_dir = "artifacts/data/processed/"
    
    # Ingestion Stage
    ingestion = DataIngestion(raw_data_path=raw_data_path)
    df = ingestion.load_data()
    
    # Transformation Stage
    transformer = DataTransformation(df)
    transformed_df, encoders = transformer.perform_transformations()
    transformer.save_data(processed_output_dir)
    
    import pandas as pd
    
    # Split data using the known target column
    X_train, X_test, y_train, y_test = transformer.split_data(target_column="FinalGrade")
    
    # Save the splits to the processed directory
    train_df = pd.concat([X_train, y_train], axis=1)
    test_df = pd.concat([X_test, y_test], axis=1)
    train_df.to_csv(Path(processed_output_dir) / "train.csv", index=False)
    test_df.to_csv(Path(processed_output_dir) / "test.csv", index=False)
    print("Train and test splits saved successfully.")
    
    print("Data Pipeline Execution Completed Successfully.")

if __name__ == "__main__":
    main()
