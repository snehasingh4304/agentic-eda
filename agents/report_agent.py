import os
import markdown


class ReportAgent:

    def __init__(self, state):
        self.state = state

    def generate_report(self):

        report = "# AI Exploratory Data Analysis Report\n\n"

        # ==========================================
        # Dataset Overview
        # ==========================================

        report += "## Dataset Overview\n\n"

        report += f"- **Rows:** {self.state['schema']['rows']}\n"
        report += f"- **Columns:** {self.state['schema']['columns']}\n"
        report += f"- **Memory Usage:** {self.state['schema']['memory_usage_kb']} KB\n\n"

        report += "### Numerical Columns\n\n"

        for column in self.state["schema"]["numeric_columns"]:
            report += f"- {column}\n"

        report += "\n### Categorical Columns\n\n"

        for column in self.state["schema"]["categorical_columns"]:
            report += f"- {column}\n"

        # ==========================================
        # Data Quality
        # ==========================================

        report += "\n---\n\n"
        report += "## Data Quality Report\n\n"

        report += (
            f"**Duplicate Rows:** "
            f"{self.state['quality']['duplicate_rows']}\n\n"
        )

        report += "### Missing Values\n\n"

        for column, value in self.state["quality"]["missing_values"].items():
            report += f"- {column}: {value}\n"

        report += "\n### Outliers\n\n"

        for column, value in self.state["quality"]["outliers"].items():
            report += f"- {column}: {value}\n"

        report += (
            f"\n**Quality Score:** "
            f"{self.state['quality']['quality_score']}%\n"
        )

        # ==========================================
        # Statistics
        # ==========================================

        report += "\n---\n\n"
        report += "## Statistical Summary\n\n"

        for column, stats in self.state["statistics"]["statistics"].items():

            report += f"### {column}\n\n"

            report += f"- Mean: {stats['mean']:.2f}\n"
            report += f"- Median: {stats['median']:.2f}\n"
            report += f"- Minimum: {stats['minimum']:.2f}\n"
            report += f"- Maximum: {stats['maximum']:.2f}\n"
            report += f"- Variance: {stats['variance']:.2f}\n"
            report += f"- Standard Deviation: {stats['std_dev']:.2f}\n"
            report += f"- Skewness: {stats['skewness']:.2f}\n"
            report += f"- Kurtosis: {stats['kurtosis']:.2f}\n\n"

        # ==========================================
        # Visualizations
        # ==========================================

        report += "\n---\n\n"
        report += "## Generated Visualizations\n\n"

        if os.path.exists("reports"):

            images = sorted(
                [
                    file
                    for file in os.listdir("reports")
                    if file.endswith(".png")
                ]
            )

            for image in images:

                report += f"""
### {image}

<img src="{image}" width="700">

<br><br>

"""

        # ==========================================
        # AI Insights
        # ==========================================

        report += "\n---\n\n"
        report += "## AI Generated Insights\n\n"

        report += self.state["insights"]

        report += "\n\n---\n\n"
        report += "## End of Report\n"

        # ==========================================
        # Save Markdown
        # ==========================================

        os.makedirs("reports", exist_ok=True)

        with open(
            "reports/report.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)

        print("✅ Markdown report generated.")

        # ==========================================
        # Markdown → HTML
        # ==========================================

        with open(
            "reports/report.md",
            "r",
            encoding="utf-8"
        ) as file:

            md_content = file.read()

        html_content = markdown.markdown(
            md_content,
            extensions=[
                "tables",
                "fenced_code"
            ]
        )

        with open(
            "templates/report_template.html",
            "r",
            encoding="utf-8"
        ) as file:

            template = file.read()

        final_html = template.replace(
            "{{REPORT}}",
            html_content
        )

        with open(
            "reports/report.html",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(final_html)

        print("✅ HTML report generated.")