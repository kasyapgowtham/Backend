import json
from pathlib import Path
import numpy as np
import requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="MyOwnModel API (Ollama + NumPy RAG)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from ada_agent import router as ada_router  # noqa: E402

app.include_router(ada_router)

OLLAMA_BASE = "http://localhost:11434"
CHAT_MODEL = "qwen2.5-coder:7b"
EMBED_MODEL = "nomic-embed-text"
DATA_DIR = Path("data")
INDEX_FILE = Path("vectors.json")


def load_index() -> list[dict]:
    if not INDEX_FILE.exists():
        return []
    return json.loads(INDEX_FILE.read_text(encoding="utf-8"))


def get_embedding(text: str) -> np.ndarray:
    resp = requests.post(
        f"{OLLAMA_BASE}/api/embed",
        json={"model": EMBED_MODEL, "input": text},
        timeout=60,
    )
    resp.raise_for_status()
    return np.array(resp.json()["embeddings"][0], dtype=np.float32)


def find_exact_file_context(prompt: str) -> str | None:
    prompt_lower = prompt.lower()
    for f in DATA_DIR.rglob("*"):
        if f.is_file() and (f.name.lower() in prompt_lower or f.stem.lower() in prompt_lower):
            content = f.read_text(encoding="utf-8", errors="ignore")
            return f"FILE: {f.relative_to(DATA_DIR)}\n{content}"
    return None


ADA_WORDS = ("ada", "accessib", "aria", "wcag", "508", "screen reader", "a11y")


def is_ada_prompt(prompt: str) -> bool:
    p = prompt.lower()
    return any(w in p for w in ADA_WORDS)


def retrieve_context(prompt: str, top_k: int = 3, ada: bool = False) -> str:
    # 1. Exact filename match first
    if not ada:
        exact = find_exact_file_context(prompt)
        if exact:
            return exact

    # 2. Vector similarity search via NumPy (dot product on L2-normalized vectors)
    records = load_index()
    if ada:  # ADA questions search only the mined ADA examples (data/ada/)
        records = [r for r in records if r["file"].replace("\\", "/").startswith("ada/")]
    if not records:
        return ""

    query_vec = get_embedding(prompt[:6000])
    scored = []
    for rec in records:
        doc_vec = np.array(rec["embedding"], dtype=np.float32)
        score = float(np.dot(query_vec, doc_vec))
        scored.append((score, rec["text"]))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_docs = [text for _, text in scored[:top_k]]
    return "\n\n---\n\n".join(top_docs)


ADA_SYSTEM = (
    "You make React code written for the Lift framework (<UX type=\"...\">) ADA/WCAG compliant. "
    "The provided examples are real fixes from our codebase: copy their conventions exactly "
    "(for example ariaLabelText on <UX>) instead of inventing attributes. "
    "Return the corrected code only, changing nothing the request does not need."
)


class GenerateRequest(BaseModel):
    prompt: str = "Give me App.js"
    max_new_tokens: int = 500
    temperature: float = 0.2


@app.get("/")
def health_check():
    return {
        "status": "ok",
        "backend": "ollama+numpy-rag",
        "chat_model": CHAT_MODEL,
        "embed_model": EMBED_MODEL,
        "indexed_chunks": len(load_index()),
    }


@app.post("/generate")
def generate_code(req: GenerateRequest):
    ada = is_ada_prompt(req.prompt)
    context = retrieve_context(req.prompt, top_k=5 if ada else 3, ada=ada)

    system_msg = ADA_SYSTEM if ada else (
        "You are a helpful coding assistant. Use the provided local files as your "
        "primary source of truth. If the user asks for a specific file, return its "
        "exact contents cleanly without mixing it with other files."
    )

    user_content = (
        f"Relevant files from codebase:\n\n{context}\n\nUser request: {req.prompt}"
        if context
        else req.prompt
    )

    resp = requests.post(
        f"{OLLAMA_BASE}/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": [
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_content},
            ],
            "stream": False,
            "options": {
                "temperature": max(0.0, min(req.temperature, 2.0)),
                "num_predict": max(32, min(req.max_new_tokens, 2048)),
            },
        },
        timeout=120,
    )
    resp.raise_for_status()
    output = resp.json()["message"]["content"]
    return {"prompt": req.prompt, "output": output}