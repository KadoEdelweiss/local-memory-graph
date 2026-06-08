# Local Memory Graph

Local Memory Graph is a local-first web app for turning private notes into a small idea graph.

It stores notes in SQLite, indexes them with SQLite FTS5, extracts keywords offline, and draws links between related notes in a browser UI. No external AI service is required.

## Features

- Add and browse notes locally
- Search notes with SQLite full-text search
- Extract recurring keywords from note text
- Build idea links from shared terms and cosine similarity
- View the result as a canvas graph
- Keep all data on your machine

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install -e ".[dev]"
python -m pytest
memory-graph
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

You can choose a database path:

```powershell
memory-graph --db data/my-notes.sqlite --port 8000
```

## API

- `GET /api/notes`
- `POST /api/notes`
- `GET /api/search?q=term`
- `GET /api/graph`

## Project Shape

- `src/local_memory_graph/app.py` - FastAPI app
- `src/local_memory_graph/storage.py` - SQLite and FTS storage
- `src/local_memory_graph/text.py` - tokenization, keywords, similarity
- `src/local_memory_graph/graph.py` - graph construction
- `src/local_memory_graph/static/` - browser UI

## Roadmap

- Add note import from Markdown files
- Add better graph layout controls
- Add topic clustering
- Add export to JSON and GraphML
- Add optional local embedding support
