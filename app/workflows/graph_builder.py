from typing import Any


class GraphBuilder:
    def build_matching_workflow(self) -> dict[str, Any]:
        nodes = [
            "START",
            "Read Resume",
            "Read JD",
            "Match Skills",
            "Generate Result",
            "END",
        ]
        edges = [
            {"from": "START", "to": "Read Resume"},
            {"from": "Read Resume", "to": "Read JD"},
            {"from": "Read JD", "to": "Match Skills"},
            {"from": "Match Skills", "to": "Generate Result"},
            {"from": "Generate Result", "to": "END"},
        ]
        return {
            "workflow": "Resume matching",
            "nodes": nodes,
            "edges": edges,
        }

    def render_text_flow(self) -> str:
        return (
            "START\n"
            " ↓\n"
            "Read Resume\n"
            " ↓\n"
            "Read JD\n"
            " ↓\n"
            "Match Skills\n"
            " ↓\n"
            "Generate Result\n"
            " ↓\n"
            "END"
        )
