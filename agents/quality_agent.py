import pandas as pd

from tools.pandas_tools import get_numeric_columns


class QualityAgent:
    def __init__(self, df):
        self.df = df

    def analyze_quality(self):

        print("\n========== DATA QUALITY REPORT ==========")

        # Missing values
        missing_values = self.df.isnull().sum().to_dict()

        print("\nMissing Values:")
        print(missing_values)

        # Duplicate rows
        duplicates = self.df.duplicated().sum()

        print(f"\nDuplicate Rows: {duplicates}")

        # Outlier Detection
        numeric_columns = get_numeric_columns(self.df)

        outlier_report = {}

        print("\nOutlier Report:")

        for column in numeric_columns:

            Q1 = self.df[column].quantile(0.25)
            Q3 = self.df[column].quantile(0.75)

            IQR = Q3 - Q1

            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR

            outliers = self.df[
                (self.df[column] < lower) |
                (self.df[column] > upper)
            ].shape[0]

            outlier_report[column] = outliers

            print(f"{column}: {outliers} outliers")

        total_cells = self.df.shape[0] * self.df.shape[1]

        missing_cells = self.df.isnull().sum().sum()

        quality_score = round(
            ((total_cells - missing_cells) / total_cells) * 100,
            2
        )

        print(f"\nData Quality Score: {quality_score}%")

        return {
            "missing_values": missing_values,
            "duplicate_rows": duplicates,
            "outliers": outlier_report,
            "quality_score": quality_score
        }