import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from pathlib import Path

class DataTransformation:
    """Handles data transformation, datamining preprocessing features, and splitting."""
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def perform_transformations(self):
        """Preprocesses the dataframe."""
        print("[DataTransformation] Starting data transformation...")
        
        # 1. Drop irrelevant columns if they exist
        cols_to_drop = ['StudentID', 'Name']
        cols_to_drop = [col for col in cols_to_drop if col in self.df.columns]
        if cols_to_drop:
            self.df.drop(columns=cols_to_drop, inplace=True)
            print(f"[DataTransformation] Dropped columns: {cols_to_drop}")

        # 2. Handle missing values (if any)
        self.df.fillna(self.df.median(numeric_only=True), inplace=True)
        # For categorical columns
        for col in self.df.select_dtypes(include=['object', 'category']).columns:
            self.df[col].fillna(self.df[col].mode()[0], inplace=True)
            
        print("[DataTransformation] Handled missing values.")

        # 2. Encode categorical variables
        label_encoders = {}
        for col in self.df.select_dtypes(include=['object']):
            le = LabelEncoder()
            self.df[col] = le.fit_transform(self.df[col])
            label_encoders[col] = le
        print("[DataTransformation] Encoded categorical variables.")
        
        return self.df, label_encoders

    def split_data(self, target_column: str, test_size: float = 0.2):
        """Splits the data into train and test sets."""
        if target_column not in self.df.columns:
            raise ValueError(f"Target column '{target_column}' not found in dataframe.")
            
        X = self.df.drop(columns=[target_column])
        y = self.df[target_column]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
        print(f"[DataTransformation] Split data into train/test with test_size={test_size}")
        return X_train, X_test, y_train, y_test

    def save_data(self, output_dir: str):
        """Saves the transformed base data."""
        os.makedirs(output_dir, exist_ok=True)
        out_path = Path(output_dir) / "clean_transformed_data.csv"
        self.df.to_csv(out_path, index=False)
        print(f"[DataTransformation] Saved clean transformed data to {out_path}")
