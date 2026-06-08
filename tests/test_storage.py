from pathlib import Path

from local_memory_graph.storage import Storage


def test_storage_add_list_and_search(tmp_path: Path):
    storage = Storage(tmp_path / "notes.sqlite")
    storage.init()

    storage.add_note("Graph idea", "Connect local notes with shared keywords.")
    storage.add_note("Garden note", "Tomatoes need regular watering.")

    notes = storage.list_notes()
    results = storage.search("keywords")

    assert len(notes) == 2
    assert len(results) == 1
    assert results[0].title == "Graph idea"
