from langgraph.graph import StateGraph, START, END

from models.graph_state import GraphState

# Nodes
from nodes.loader_node import loader_node
from nodes.schema_node import schema_node
from nodes.quality_node import quality_node
from nodes.cleaning_node import cleaning_node
from nodes.statistics_node import statistics_node
from nodes.visualization_node import visualization_node
from nodes.insight_node import insight_node
from nodes.report_node import report_node
from nodes.pdf_node import pdf_node


def create_graph():

    workflow = StateGraph(GraphState)

    # ==========================
    # Add Nodes
    # ==========================

    workflow.add_node("loader", loader_node)
    workflow.add_node("schema", schema_node)
    workflow.add_node("quality", quality_node)
    workflow.add_node("cleaning", cleaning_node)
    workflow.add_node("statistics", statistics_node)
    workflow.add_node("visualization", visualization_node)
    workflow.add_node("insight", insight_node)
    workflow.add_node("report", report_node)
    workflow.add_node("pdf", pdf_node)

    # ==========================
    # Add Edges
    # ==========================

    workflow.add_edge(START, "loader")

    workflow.add_edge("loader", "schema")

    workflow.add_edge("schema", "quality")

    workflow.add_edge("quality", "cleaning")

    workflow.add_edge("cleaning", "statistics")

    workflow.add_edge("statistics", "visualization")

    workflow.add_edge("visualization", "insight")

    workflow.add_edge("insight", "report")

    workflow.add_edge("report", "pdf")

    workflow.add_edge("pdf", END)

    # ==========================
    # Compile Graph
    # ==========================

    return workflow.compile()