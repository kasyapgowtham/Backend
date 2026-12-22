"""ADA compliance agent for Lift-framework (<UX type="...">) projects.

Flow:  request + target file -> detect UX component types -> retrieve the most relevant
       real ADA fix pairs / good patterns (ada_knowledge.jsonl + ada_vectors.json)
       -> Ollama proposes SEARCH/REPLACE edits -> edits validated against the file
       -> unified diff returned; file written only when apply=true.
"""
import difflib
import json
import os
import re
from pathlib import Path

import numpy as np
import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

OLLAMA_BASE = os.getenv("OLLAMA_BASE", "http://localhost:11434")
CHAT_MODEL = os.getenv("ADA_CHAT_MODEL", "qwen2.5-coder:7b")
EMBED_MODEL = "nomic-embed-text"
KNOWLEDGE = Path("ada_knowledge.jsonl")
VECTORS = Path("ada_vectors.json")
# Folders the agent may edit. Comma-separated env var; target files must live under one.
ALLOWED_ROOTS = [Path(p).resolve() for p in os.getenv("ADA_ALLOWED_ROOTS", "").split(",") if p.strip()]

ALIASES = {  # words developers use -> Lift UX types
    "combobox": ["select", "multiSelect"], "dropdown": ["select", "multiSelect"],
    "select": ["select"], "multiselect": ["multiSelect"],
    "checkboxgroup": ["checkboxGroup"], "checkbox": ["checkbox", "checkboxGroup"],
    "radio": ["radioButton", "radioGroup"], "radiogroup": ["radioGroup"],
    "date": ["date"], "datepicker": ["date"], "datatable": ["dataTable"], "table": ["dataTable"],
    "modal": ["modal"], "dialog": ["modal"], "link": ["hyperLink"], "hyperlink": ["hyperLink"],
    "button": ["button", "buttonGroup"], "textarea": ["textarea"], "textbox": ["text"],
    "currency": ["currency"], "ssn": ["ssn"], "label": ["label"], "header": ["header"],
}
UX_TYPE = re.compile(r"<UX\b[^>]*?\btype=[\"']([A-Za-z]+)[\"']")

router = APIRouter(prefix="/ada", tags=["ada"])


def _load_knowledge() -> list[dict]:
    if not KNOWLEDGE.exists():
        return []
    return [json.loads(l) for l in KNOWLEDGE.read_text(encoding="utf-8").splitlines() if l.strip()]


def _embed(text: str) -> np.ndarray:
    r = requests.post(f"{OLLAMA_BASE}/api/embed", json={"model": EMBED_MODEL, "input": text[:6000]}, timeout=60)
    r.raise_for_status()
    v = np.array(r.json()["embeddings"][0], dtype=np.float32)
    return v / (np.linalg.norm(v) or 1.0)


def record_text(rec: dict) -> str:
    return f"{' '.join(rec['ux_types'])}\n{rec.get('message', '')}\n{rec['after']}"


def detect_types(request: str, source: str) -> list[str]:
    wanted: list[str] = []
    for word in re.findall(r"[a-z]+", request.lower()):
        wanted += ALIASES.get(word, [])
    if wanted:  # user named specific components: only those matter
        return sorted(set(wanted))
    return sorted(set(UX_TYPE.findall(source)) - {"column", "row", "para", "section", "lineBreak", "page", "card"})


def retrieve(request: str, types: list[str], k: int = 4) -> list[dict]:
    records = _load_knowledge()
    if not records:
        return []
    scored = [(len(set(r["ux_types"]) & set(types)) * 1.0 + (0.5 if r["kind"] == "fix_pair" else 0), r) for r in records]
    try:
        vecs = json.loads(VECTORS.read_text()) if VECTORS.exists() else {}
        q = _embed(f"{' '.join(types)} {request}")
        scored = [(s + float(np.dot(q, np.array(vecs[str(i)], dtype=np.float32))), r)
                  for i, ((s, r)) in enumerate(scored) if str(i) in vecs]
    except Exception:
        pass  # Ollama embeddings unavailable -> type-overlap ranking only
    scored.sort(key=lambda x: x[0], reverse=True)
    picked, seen = [], set()
    for _, r in scored:
        key = (r["kind"], r["after"][:80])
        if key in seen:
            continue
        seen.add(key)
        picked.append(r)
        if len(picked) == k:
            break
    return picked


def format_examples(examples: list[dict]) -> str:
    out = []
    for i, e in enumerate(examples, 1):
        if e["kind"] == "fix_pair":
            out.append(f"### Example {i} (real fix, {e['file']})\nBEFORE:\n{e['before']}\nAFTER:\n{e['after']}")
        else:
            out.append(f"### Example {i} (already-compliant {','.join(e['ux_types'])})\n{e['after']}")
    return "\n\n".join(out)


SYSTEM = (
    "You make React (Lift framework, <UX type=\"...\">) code ADA/WCAG 2.1 AA compliant. "
    "Follow the conventions shown in the examples exactly (e.g. use ariaLabelText on <UX>, "
    "not ad-hoc attributes, when the examples do). Change ONLY what the request needs.\n"
    "Reply with one or more edit blocks and nothing else, in this exact format:\n"
    "<<<<<<< SEARCH\n(exact lines copied from the file)\n=======\n(replacement lines)\n>>>>>>> REPLACE"
)
BLOCK = re.compile(r"<<<<<<< SEARCH\n(.*?)\n=======\n(.*?)\n>>>>>>> REPLACE", re.S)


def apply_edits(source: str, reply: str) -> tuple[str, list[str]]:
    errors, new = [], source
    blocks = BLOCK.findall(reply)
    if not blocks:
        errors.append("model returned no SEARCH/REPLACE blocks")
    for n, (search, replace) in enumerate(blocks, 1):
        if new.count(search) != 1:
            errors.append(f"block {n}: SEARCH text matched {new.count(search)} times (needs exactly 1)")
            continue
        new = new.replace(search, replace, 1)
    return new, errors


def resolve_target(file: str) -> Path:
    p = Path(file).resolve()
    if not ALLOWED_ROOTS:
        raise HTTPException(400, "Set ADA_ALLOWED_ROOTS to the project folder(s) the agent may edit.")
    if not any(p.is_relative_to(r) for r in ALLOWED_ROOTS):
        raise HTTPException(403, "File is outside ADA_ALLOWED_ROOTS.")
    if p.suffix not in {".jsx", ".js", ".tsx"} or not p.is_file():
        raise HTTPException(404, "Target must be an existing .jsx/.js/.tsx file.")
    return p


class FixRequest(BaseModel):
    file: str
    request: str = "Make this file ADA compliant"
    apply: bool = False  # default is a dry run: returns the diff only


@router.post("/fix")
def fix(req: FixRequest):
    path = resolve_target(req.file)
    source = path.read_text(encoding="utf-8")
    types = detect_types(req.request, source)
    examples = retrieve(req.request, types)

    user = (f"Reference ADA conventions from our codebase:\n\n{format_examples(examples)}\n\n"
            f"FILE {path.name}:\n{source}\n\nREQUEST: {req.request}")
    r = requests.post(f"{OLLAMA_BASE}/api/chat", json={
        "model": CHAT_MODEL, "stream": False,
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
        "options": {"temperature": 0.1, "num_ctx": 16384, "num_predict": 2048},
    }, timeout=300)
    r.raise_for_status()
    reply = r.json()["message"]["content"]

    new, errors = apply_edits(source, reply)
    diff = "".join(difflib.unified_diff(source.splitlines(True), new.splitlines(True), path.name, path.name))
    applied = False
    if req.apply and diff and not errors:
        path.write_text(new, encoding="utf-8")
        applied = True
    return {"file": str(path), "ux_types": types, "examples_used": [e.get("file") for e in examples],
            "errors": errors, "diff": diff, "applied": applied}
