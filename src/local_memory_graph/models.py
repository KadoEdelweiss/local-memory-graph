from __future__ import annotations

from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    body: str = Field(min_length=1)


class Note(BaseModel):
    id: int
    title: str
    body: str
    created_at: str
    updated_at: str
    keywords: list[str]


class GraphNode(BaseModel):
    id: int
    title: str
    keywords: list[str]


class GraphEdge(BaseModel):
    source: int
    target: int
    weight: float
    reasons: list[str]


class Graph(BaseModel):
    nodes: list[GraphNode]
    edges: list[GraphEdge]
