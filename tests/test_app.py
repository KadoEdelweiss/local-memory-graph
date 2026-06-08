from fastapi.testclient import TestClient

from local_memory_graph.app import create_app


def test_api_note_flow(tmp_path):
    client = TestClient(create_app(tmp_path / "app.sqlite"))

    response = client.post(
        "/api/notes",
        json={"title": "Local search", "body": "Search private notes with sqlite fts."},
    )
    assert response.status_code == 201

    notes = client.get("/api/notes").json()
    graph = client.get("/api/graph").json()

    assert notes[0]["title"] == "Local search"
    assert graph["nodes"][0]["title"] == "Local search"
