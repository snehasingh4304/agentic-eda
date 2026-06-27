from agents.quality_agent import QualityAgent
from models.graph_state import GraphState


def quality_node(state: GraphState):

    print("\n========== QUALITY NODE ==========\n")

    quality = QualityAgent(
        state["dataset"]
    ).analyze_quality()

    return {
        "quality": quality
    }