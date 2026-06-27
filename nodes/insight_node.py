from agents.insight_agent import InsightAgent
from models.graph_state import GraphState


def insight_node(state: GraphState):

    print("\n========== INSIGHT NODE ==========\n")

    insights = InsightAgent(state).generate_insights()

    return {
        "insights": insights
    }