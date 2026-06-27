import pandas as pd

class CleaningAgent:
    def __init__(self, df):
        self.df = df.copy()

    def clean_data(self):
        print("\n========== DATA CLEANING ==========")

        # Remove duplicate rows
        duplicate_count = self.df.duplicated().sum()
        self.df = self.df.drop_duplicates()

        print(f"Removed {duplicate_count} duplicate rows.")

        # Fill missing values
        numeric_columns = self.df.select_dtypes(include=["number"]).columns
        categorical_columns = self.df.select_dtypes(include=["object", "category"]).columns

        for column in numeric_columns:
            self.df[column] = self.df[column].fillna(self.df[column].median())

        for column in categorical_columns:
            if not self.df[column].mode().empty:
                self.df[column] = self.df[column].fillna(self.df[column].mode()[0])

        print("Missing values handled.")

        print(f"Final Dataset Shape: {self.df.shape}")

        return self.df