"""Embed ada_knowledge.jsonl with Ollama -> ada_vectors.json (keyed by line number).
Run after ada_mine.py:  python ada_index.py
"""
import json

from ada_agent import KNOWLEDGE, VECTORS, _embed, _load_knowledge, record_text

records = _load_knowledge()
if not records:
    raise SystemExit(f"{KNOWLEDGE} is empty - run ada_mine.py first")
vecs = {str(i): _embed(record_text(r)).tolist() for i, r in enumerate(records)}
VECTORS.write_text(json.dumps(vecs), encoding="utf-8")
print(f"Embedded {len(vecs)} ADA records -> {VECTORS}")
