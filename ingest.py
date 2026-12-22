import json
from pathlib import Path
import requests

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
EMBED_MODEL = "nomic-embed-text"
DATA_DIR = Path("data")
INDEX_FILE = Path("vectors.json")
ALLOWED_EXTS = {".txt", ".py", ".cs", ".js", ".jsx", ".ts", ".tsx", ".json", ".md"}


def get_embedding(text: str) -> list[float]:
    resp = requests.post(
        OLLAMA_EMBED_URL,
        json={"model": EMBED_MODEL, "input": text},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()["embeddings"][0]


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


files = [p for p in DATA_DIR.rglob("*") if p.is_file() and p.suffix in ALLOWED_EXTS]
if not files:
    raise FileNotFoundError("No supported files found in data/")

records = []
for f in files:
    content = f.read_text(encoding="utf-8", errors="ignore").strip()
    if not content:
        continue

    rel_path = str(f.relative_to(DATA_DIR))
    is_ada = rel_path.replace("\\", "/").startswith("ada/")
    for i, chunk in enumerate(chunk_sections(content) if is_ada else chunk_text(content)):
        doc_text = f"FILE: {rel_path}\n{chunk}"
        emb = get_embedding(doc_text)
        records.append({
            "id": f"{rel_path}::chunk_{i}",
            "file": rel_path,
            "chunk": i,
            "text": doc_text,
            "embedding": emb,
        })

INDEX_FILE.write_text(json.dumps(records), encoding="utf-8")
print(f"Indexed {len(files)} file(s) into {len(records)} chunk(s) in {INDEX_FILE}")