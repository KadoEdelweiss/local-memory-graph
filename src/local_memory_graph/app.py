from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .graph import build_graph
from .models import Graph, Note, NoteCreate
from .storage import Storage


def default_db_path() -> Path:
    return Path(os.environ.get("MEMORY_GRAPH_DB", "data/memory_graph.sqlite")).resolve()


def create_app(db_path: Path | None = None) -> FastAPI:
    app = FastAPI(title="Local Memory Graph", version="0.1.0")
    storage = Storage(db_path or default_db_path())
    storage.init()

    static_dir = Path(__file__).parent / "static"
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

    @app.get("/", include_in_schema=False)
    def index() -> FileResponse:
        return FileResponse(static_dir / "index.html")

    @app.get("/api/notes", response_model=list[Note])
    def list_notes() -> list[Note]:
        return storage.list_notes()

    @app.post("/api/notes", response_model=Note, status_code=201)
    def add_note(payload: NoteCreate) -> Note:
        return storage.add_note(payload.title, payload.body)

    @app.get("/api/search", response_model=list[Note])
    def search_notes(q: str) -> list[Note]:
        return storage.search(q)

    @app.get("/api/graph", response_model=Graph)
    def graph() -> Graph:
        return build_graph(storage.list_notes())

    return app


app = create_app()
