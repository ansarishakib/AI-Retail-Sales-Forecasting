import pandas as pd


class DataPreprocessor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        """Load CSV dataset"""
        self.df = pd.read_csv(self.file_path)
        print(" Dataset Loaded Successfully")
        print(f"Shape : {self.df.shape}")
        return self.df

    def basic_info(self):
        """Display dataset information"""
        print("\n========== Dataset Information ==========")
        print(self.df.info())

        print("\n========== First 5 Rows ==========")
        print(self.df.head())

        print("\n========== Missing Values ==========")
        print(self.df.isnull().sum())

        print("\n========== Duplicate Rows ==========")
        print(self.df.duplicated().sum())

        print("\n========== Statistical Summary ==========")
        print(self.df.describe())

    def clean_data(self):
        """Clean dataset"""

        # Convert date column into datetime format
        self.df["date"] = pd.to_datetime(self.df["date"])

        # Remove duplicate rows
        self.df.drop_duplicates(inplace=True)

        # Fill missing numeric values with median
        numeric_cols = self.df.select_dtypes(include=["number"]).columns

        for col in numeric_cols:
            self.df[col] = self.df[col].fillna(self.df[col].median())

        print("\n Dataset Cleaned Successfully")

        return self.df

    def feature_engineering(self):
        """Create additional useful features"""

        # Existing features
        self.df["year"] = self.df["date"].dt.year
        self.df["day"] = self.df["date"].dt.day
        self.df["week"] = self.df["date"].dt.isocalendar().week.astype(int)
        self.df["quarter"] = self.df["date"].dt.quarter

        # New features
        self.df["dayofyear"] = self.df["date"].dt.dayofyear
        self.df["is_weekend"] = self.df["weekday"].isin([5, 6]).astype(int)

        print(" Feature Engineering Completed")

        return self.df

    def save_clean_data(self, output_path):
        self.df.to_csv(output_path, index=False)
        print(f"\n Clean dataset saved to {output_path}")