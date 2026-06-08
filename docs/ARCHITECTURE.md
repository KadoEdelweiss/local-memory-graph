# Architecture

Local Memory Graph is intentionally small and local-first.

## Data Flow

1. The browser sends notes to the FastAPI app.
2. The app stores notes in SQLite.
3. SQLite FTS5 indexes note titles and bodies for local search.
4. The graph builder tokenizes notes, extracts keywords, and links related notes by cosine similarity and shared keywords.
5. The browser renders the graph on a canvas.

## Privacy

The app does not call external APIs. Notes stay in the configured SQLite database.

## Current Limits

- Similarity is lexical, not embedding-based.
- The graph layout is simple and deterministic.
- There is no authentication because the app is designed for local use.
