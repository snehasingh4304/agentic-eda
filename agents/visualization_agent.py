import os
import matplotlib.pyplot as plt

from tools.pandas_tools import get_numeric_columns

class VisualizationAgent:
    def __init__(self, df):
        self.df = df

        # Create reports folder if it doesn't exist
        os.makedirs("reports", exist_ok=True)

    def generate_visualizations(self):

        print("\n========== GENERATING VISUALIZATIONS ==========\n")

        numeric_columns = get_numeric_columns(self.df)

        # Histogram for every numeric column
        for column in numeric_columns:

            plt.figure(figsize=(6,4))
            self.df[column].hist(bins=20)

            plt.title(f"Histogram of {column}")
            plt.xlabel(column)
            plt.ylabel("Frequency")

            plt.tight_layout()

            filename = f"reports/{column}_histogram.png"

            plt.savefig(filename)
            plt.close()

            print(f"Saved {filename}")

        # Boxplots
        for column in numeric_columns:

            plt.figure(figsize=(6,4))

            self.df.boxplot(column=column)

            plt.title(f"Boxplot of {column}")

            plt.tight_layout()

            filename = f"reports/{column}_boxplot.png"

            plt.savefig(filename)
            plt.close()

            print(f"Saved {filename}")

        # Correlation Heatmap
        correlation = self.df[numeric_columns].corr()

        plt.figure(figsize=(8,6))

        plt.imshow(correlation, cmap="coolwarm")

        plt.xticks(range(len(numeric_columns)), numeric_columns, rotation=45)
        plt.yticks(range(len(numeric_columns)), numeric_columns)

        plt.colorbar()

        plt.title("Correlation Heatmap")

        plt.tight_layout()

        filename = "reports/correlation_heatmap.png"

        plt.savefig(filename)

        plt.close()

        print(f"Saved {filename}")