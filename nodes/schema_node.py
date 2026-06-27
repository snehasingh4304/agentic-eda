from agents.schema_agent import SchemaAgent
from models.graph_state import GraphState


def schema_node(state: GraphState):

    print("\n========== SCHEMA NODE ==========\n")

    schema = SchemaAgent(
        state["dataset"]
    ).analyze_schema()

    return {
        "schema": schema
    }