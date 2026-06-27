import pandas as pd

class SchemaAgent:

    def __init__(self, df):
        self.df = df

    def analyze_schema(self):

        numeric_columns = self.df.select_dtypes(include=["number"]).columns.tolist()

        categorical_columns = self.df.select_dtypes(include=["object", "category"]).columns.tolist()

        schema = {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "column_names": self.df.columns.tolist(),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "numeric_columns": numeric_columns,
            "categorical_columns": categorical_columns,
            "missing_values": self.df.isnull().sum().to_dict(),
            "memory_usage_kb": float(round(
                self.df.memory_usage(deep=True).sum() / 1024, 2
            ))
        }

        # Optional: Keep printing while you're developing
        print("\n========== DATASET SCHEMA ==========")
        print(f"\nRows: {schema['rows']}")
        print(f"Columns: {schema['columns']}")

        print("\nColumn Names:")
        print(schema["column_names"])

        print("\nData Types:")
        print(schema["data_types"])

        print("\nNumeric Columns:")
        print(schema["numeric_columns"])

        print("\nCategorical Columns:")
        print(schema["categorical_columns"])

        print("\nMissing Values:")
        print(schema["missing_values"])

        print("\nMemory Usage:")
        print(f"{schema['memory_usage_kb']} KB")

        return schema