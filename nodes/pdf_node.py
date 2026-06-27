from agents.pdf_report_agent import PDFReportAgent
from models.graph_state import GraphState


def pdf_node(state: GraphState):

    print("\n========== PDF NODE ==========\n")

    pdf = PDFReportAgent()

    pdf.generate()

    return {}