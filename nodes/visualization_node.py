from agents.visualization_agent import VisualizationAgent
from models.graph_state import GraphState


def visualization_node(state: GraphState):

    print("\n========== VISUALIZATION NODE ==========\n")

    visualizer = VisualizationAgent(
        state["dataset"]
    )

    visualizer.generate_visualizations()

    return {}