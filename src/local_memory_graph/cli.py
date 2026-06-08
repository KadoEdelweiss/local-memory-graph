from __future__ import annotations

import argparse
from pathlib import Path

import uvicorn


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Local Memory Graph web app.")
    parser.add_argument("--db", type=Path, default=Path("data/memory_graph.sqlite"))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    import local_memory_graph.app as app_module

    app_module.app = app_module.create_app(args.db)
    uvicorn.run(app_module.app, host=args.host, port=args.port)
    return 0
