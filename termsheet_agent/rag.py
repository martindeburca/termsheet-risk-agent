"""Retrieval over the pricing-model knowledge base.

The knowledge base is a folder of markdown notes (one per pricing model). Each note is
split into sections on ``## `` headings; every section becomes a retrievable chunk. A
persistent Chroma collection is built on first use and reused thereafter.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path

from .config import get_settings

COLLECTION_NAME = "termsheet_knowledge"


@dataclass
class Chunk:
    id: str
    text: str
    source: str  # filename
    heading: str


def _split_markdown(path: Path) -> list[Chunk]:
    """Split a markdown note into chunks on level-2 (``## ``) headings."""
    text = path.read_text(encoding="utf-8")
    chunks: list[Chunk] = []
    heading = path.stem
    buffer: list[str] = []

    def flush() -> None:
        body = "\n".join(buffer).strip()
        if body:
            cid = hashlib.sha1(f"{path.name}:{heading}:{body}".encode()).hexdigest()[:16]
            chunks.append(Chunk(id=cid, text=body, source=path.name, heading=heading))

    for line in text.splitlines():
        if line.startswith("## "):
            flush()
            heading = line[3:].strip()
            buffer = [line]
        else:
            buffer.append(line)
    flush()
    return chunks


def load_chunks() -> list[Chunk]:
    settings = get_settings()
    notes = sorted(settings.knowledge_dir.glob("*.md"))
    chunks: list[Chunk] = []
    for note in notes:
        chunks.extend(_split_markdown(note))
    return chunks


def _embedding_fn():
    from chromadb.utils import embedding_functions

    settings = get_settings()
    return embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=settings.embedding_model
    )


def get_collection(rebuild: bool = False):
    """Return the Chroma collection, building/refreshing it from the knowledge base."""
    import chromadb

    settings = get_settings()
    client = chromadb.PersistentClient(path=str(settings.chroma_path))

    if rebuild:
        try:
            client.delete_collection(COLLECTION_NAME)
        except Exception:
            pass

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME, embedding_function=_embedding_fn()
    )

    chunks = load_chunks()
    # Only (re)index chunks not already present, keyed by stable content hash.
    existing = set(collection.get().get("ids", []))
    new = [c for c in chunks if c.id not in existing]
    if new:
        collection.add(
            ids=[c.id for c in new],
            documents=[c.text for c in new],
            metadatas=[{"source": c.source, "heading": c.heading} for c in new],
        )
    return collection


def retrieve(query: str, k: int | None = None) -> list[Chunk]:
    """Return the top-k knowledge-base chunks most relevant to ``query``."""
    settings = get_settings()
    k = k or settings.rag_top_k
    collection = get_collection()
    res = collection.query(query_texts=[query], n_results=k)

    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    ids = res.get("ids", [[]])[0]
    out: list[Chunk] = []
    for cid, doc, meta in zip(ids, docs, metas):
        out.append(
            Chunk(id=cid, text=doc, source=meta.get("source", "?"), heading=meta.get("heading", ""))
        )
    return out
