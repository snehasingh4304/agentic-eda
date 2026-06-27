from agents.loader_agent import LoaderAgent
from models.graph_state import GraphState


def loader_node(state: GraphState):

    print("\n========== LOADER NODE ==========\n")

    loader = LoaderAgent("datasets/iris.csv")

    dataset = loader.load_data()

    return {
        "dataset": dataset
    }