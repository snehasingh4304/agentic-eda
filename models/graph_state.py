from typing import TypedDict, Any

class GraphState(TypedDict, total=False):
    dataset_path: str
    dataset: Any
    schema: dict
    quality: dict
    statistics: dict
    insights: str
    report_path: str