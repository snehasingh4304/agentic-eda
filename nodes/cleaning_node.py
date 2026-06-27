from agents.cleaning_agent import CleaningAgent
from models.graph_state import GraphState


def cleaning_node(state: GraphState):

    print("\n========== CLEANING NODE ==========\n")

    cleaner = CleaningAgent(
        state["dataset"]
    )

    cleaned_dataset = cleaner.clean_data()

    return {
        "dataset": cleaned_dataset
    }