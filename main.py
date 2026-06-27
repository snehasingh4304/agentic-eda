from pprint import pprint

from models.state import PipelineState

from agents.loader_agent import LoaderAgent
from agents.schema_agent import SchemaAgent
from agents.quality_agent import QualityAgent
from agents.cleaning_agent import CleaningAgent
from agents.visualization_agent import VisualizationAgent
from agents.statistics_agent import StatisticsAgent
from agents.insight_agent import InsightAgent
from agents.report_agent import ReportAgent
from agents.pdf_report_agent import PDFReportAgent


def main():

    file_path = "datasets/iris.csv"

    # Shared pipeline state
    state = PipelineState()

    # ===========================
    # Loader Agent
    # ===========================
    loader = LoaderAgent(file_path)
    state.dataset = loader.load_data()

    print("\nFirst 5 Rows:")
    print(state.dataset.head())

    # ===========================
    # Schema Agent
    # ===========================
    schema = SchemaAgent(state.dataset)
    state.schema = schema.analyze_schema()

    pprint(state.schema)

    # ===========================
    # Quality Agent
    # ===========================
    quality = QualityAgent(state.dataset)
    state.quality = quality.analyze_quality()

    # ===========================
    # Cleaning Agent
    # ===========================
    cleaner = CleaningAgent(state.dataset)
    state.dataset = cleaner.clean_data()

    print("\nCleaned Dataset Preview:")
    print(state.dataset.head())

    # ===========================
    # Visualization Agent
    # ===========================
    visualizer = VisualizationAgent(state.dataset)
    visualizer.generate_visualizations()

    # ===========================
    # Statistics Agent
    # ===========================
    statistics = StatisticsAgent(state.dataset)
    state.statistics = statistics.generate_statistics()

    pprint(state.statistics)

    # ===========================
    # AI Insight Agent
    # ===========================
    insight = InsightAgent(state)
    state.insights = insight.generate_insights()

    print("\n========== AI INSIGHTS ==========\n")
    print(state.insights)

    # ===========================
    # HTML Report
    # ===========================
    report = ReportAgent(state)
    report.generate_report()

    # ===========================
    # PDF Report
    # ===========================
    pdf = PDFReportAgent()
    pdf.generate()

    print("\n✅ Pipeline Completed Successfully!")


if __name__ == "__main__":
    main()