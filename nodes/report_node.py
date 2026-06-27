from agents.report_agent import ReportAgent
from models.graph_state import GraphState


def report_node(state: GraphState):

    print("\n========== REPORT NODE ==========\n")

    report = ReportAgent(state)

    report.generate_report()

    return {
        "report_path": "reports/report.html"
    }