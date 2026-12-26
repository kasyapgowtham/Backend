import json
from pathlib import Path
import requests

OLLAMA_EMBED_URL = "http://127.0.0.1:11434/api/embed"
EMBED_MODEL = "nomic-embed-text"
DATA_DIR = Path("data")
INDEX_FILE = Path("vectors.json")
ALLOWED_EXTS = {".txt", ".py", ".cs", ".js", ".jsx", ".ts", ".tsx", ".json", ".md"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git", "__pycache__", "venv"}
BATCH_SIZE = 32


def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    resp = requests.post(
        OLLAMA_EMBED_URL,
        json={"model": EMBED_MODEL, "input": texts},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["embeddings"]


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 150) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def chunk_sections(text: str, max_len: int = 3500) -> list[str]:
    """ADA files hold whole before/after examples separated by '---'. Keep each example intact."""
    return [sec.strip()[:max_len] for sec in text.split("\n---\n") if sec.strip()]


files = [
    p for p in DATA_DIR.rglob("*")
    if p.is_file()
    and p.suffix in ALLOWED_EXTS
    and not any(part in SKIP_DIRS for part in p.parts)
]
if not files:
    raise FileNotFoundError("No supported files found in data/")

# 1. Collect all chunks first
pending = []
for f in files:
    content = f.read_text(encoding="utf-8", errors="ignore").strip()
    if not content:
        continue

    rel_path = str(f.relative_to(DATA_DIR))
    is_ada = (
        rel_path.replace("\\", "/").startswith("ada/")
        or f.name.lower() == "ada_quick_reference.md"
    )    
    for i, chunk in enumerate(chunk_sections(content) if is_ada else chunk_text(content)):
        pending.append((rel_path, i, f"FILE: {rel_path}\n{chunk}"))

print(f"Found {len(files)} file(s), {len(pending)} chunk(s). Embedding in batches of {BATCH_SIZE}...", flush=True)

# 2. Embed in batches with live progress
records = []
for start in range(0, len(pending), BATCH_SIZE):
    batch = pending[start : start + BATCH_SIZE]
    embs = get_embeddings_batch([item[2] for item in batch])
    for (rel_path, i, doc_text), emb in zip(batch, embs):
        records.append({
            "id": f"{rel_path}::chunk_{i}",
            "file": rel_path,
            "chunk": i,
            "text": doc_text,
            "embedding": emb,
        })
    print(f"Embedded {len(records)}/{len(pending)} chunks...", flush=True)

INDEX_FILE.write_text(json.dumps(records), encoding="utf-8")
print(f"Done! Indexed {len(files)} file(s) into {len(records)} chunk(s) in {INDEX_FILE}")