from __future__ import annotations

from itertools import combinations

from .models import Graph, GraphEdge, GraphNode, Note
from .text import cosine_similarity, shared_keywords, term_vector


def build_graph(notes: list[Note], threshold: float = 0.12) -> Graph:
    vectors = {note.id: term_vector(f"{note.title} {note.body}") for note in notes}
    edges: list[GraphEdge] = []

    for left, right in combinations(notes, 2):
        weight = cosine_similarity(vectors[left.id], vectors[right.id])
        reasons = shared_keywords(f"{left.title} {left.body}", f"{right.title} {right.body}")
        if weight >= threshold or len(reasons) >= 2:
            edges.append(
                GraphEdge(
                    source=left.id,
                    target=right.id,
                    weight=round(weight, 3),
                    reasons=reasons,
                )
            )

    nodes = [GraphNode(id=note.id, title=note.title, keywords=note.keywords) for note in notes]
    return Graph(nodes=nodes, edges=sorted(edges, key=lambda edge: edge.weight, reverse=True))
