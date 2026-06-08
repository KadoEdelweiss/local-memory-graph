from local_memory_graph.graph import build_graph
from local_memory_graph.models import Note


def make_note(note_id: int, title: str, body: str) -> Note:
    return Note(
        id=note_id,
        title=title,
        body=body,
        created_at="2026-01-01 00:00:00",
        updated_at="2026-01-01 00:00:00",
        keywords=[],
    )


def test_build_graph_links_related_notes():
    notes = [
        make_note(1, "Privacy notes", "Local storage keeps private memory notes offline."),
        make_note(2, "Offline graph", "A memory graph connects local notes by shared ideas."),
        make_note(3, "Cooking", "Bread dough needs flour and water."),
    ]

    graph = build_graph(notes)

    assert len(graph.nodes) == 3
    assert any({edge.source, edge.target} == {1, 2} for edge in graph.edges)
    assert not any({edge.source, edge.target} == {1, 3} for edge in graph.edges)
