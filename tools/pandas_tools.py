import pandas as pd

def get_numeric_columns(df):
    return [
        col for col in df.select_dtypes(include=["number"]).columns
        if col.lower() not in ["id", "index"]
    ]