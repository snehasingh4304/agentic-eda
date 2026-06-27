from agents.statistics_agent import StatisticsAgent
from models.graph_state import GraphState


def statistics_node(state: GraphState):

    print("\n========== STATISTICS NODE ==========\n")

    statistics = StatisticsAgent(
        state["dataset"]
    ).generate_statistics()

    return {
        "statistics": statistics
    }