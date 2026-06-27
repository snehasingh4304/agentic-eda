import pandas as pd

from tools.pandas_tools import get_numeric_columns

class StatisticsAgent:

    def __init__(self, df):
        self.df = df

    def generate_statistics(self):

        statistics = {}

        numeric_columns = get_numeric_columns(self.df)

        for column in numeric_columns:

            mode = self.df[column].mode()

            statistics[column] = {
                "mean": float(self.df[column].mean()),
                "median": float(self.df[column].median()),
                "mode": float(mode.iloc[0]) if not mode.empty else None,
                "minimum": float(self.df[column].min()),
                "maximum": float(self.df[column].max()),
                "variance": float(self.df[column].var()),
                "std_dev": float(self.df[column].std()),
                "skewness": float(self.df[column].skew()),
                "kurtosis": float(self.df[column].kurt()),
                "quartiles": {
                    "Q1": float(self.df[column].quantile(0.25)),
                    "Q2": float(self.df[column].quantile(0.50)),
                    "Q3": float(self.df[column].quantile(0.75))
                }
            }

        correlation = self.df[numeric_columns].corr().to_dict()

        return {
            "statistics": statistics,
            "correlation": correlation
        }