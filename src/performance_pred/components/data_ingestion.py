import pandas as pd
from pathlib import Path

class DataIngestion:
    """Handles the ingestion of raw data."""
    def __init__(self, raw_data_path: str):
        self.raw_data_path = Path(raw_data_path)

    def load_data(self) -> pd.DataFrame:
        """Loads data from the source path."""
        print(f"[DataIngestion] Reading raw data from {self.raw_data_path}")
        df = pd.read_csv(self.raw_data_path)
        print(f"[DataIngestion] Successfully loaded data. Shape: {df.shape}")
        return df
