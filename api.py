import json
import re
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

OLLAMA_BASE = "http://127.0.0.1:11434"
CHAT_MODEL = "qwen2.5-coder:7b"
EMBED_MODEL = "nomic-embed-text"
DATA_DIR = Path("data")
INDEX_FILE = Path("vectors.json")

COMPONENT_MAP = {
    "textbox": "ada_text.md",
    "text box": "ada_text.md",
    "text field": "ada_text.md",
    "input": "ada_text.md",
    "textarea": "ada_textarea.md",
    "text area": "ada_textarea.md",
    "combobox": "ada_text.md",     # contains <UX type="select"> example
    "combo box": "ada_text.md",
    "dropdown": "ada_text.md",
    "select": "ada_text.md",
    "checkbox": "ada_checkbox.md",
    "checkboxgroup": "ada_checkboxGroup.md",
    "button": "ada_button.md",
    "buttongroup": "ada_buttonGroup.md",
    "date": "ada_date.md",
    "currency": "ada_currency.md",
    "ssn": "ada_ssn.md",
    "datatable": "ada_dataTable.md",
    "table": "ada_dataTable.md",
    "tooltip": "ada_tooltip.md",
    "badge": "ada_badge.md",
    "spinner": "ada_customspinner.md",
    "download": "ada_downloadFile.md",
    "timepicker": "ada_timepicker.md",
    "tabbedsection": "ada_tabbedSection.md",
    "tabpanel": "ada_tabPanel.md",
    "templateeditor": "ada_templateEditor.md",
}


def load_index() -> tuple[list[str], np.ndarray | None]:
    if not INDEX_FILE.exists():
        return [], None
    records = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
    if not records:
        return [], None
    texts = [rec["text"] for rec in records]
    matrix = np.array([rec["embedding"] for rec in records], dtype=np.float32)
    return texts, matrix


# Load once at startup for instant search
DOC_TEXTS, DOC_MATRIX = load_index()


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
        if not f.is_file():
            continue
        rel = str(f.relative_to(DATA_DIR)).replace("\\", "/")
        # Skip ada/*.md and ada_quick_reference.md so retrieval picks the best chunks instead of dumping a huge file
        if rel.startswith("ada/") or f.name.lower() == "ada_quick_reference.md":
            continue
        if f.name.lower() in prompt_lower or f.stem.lower() in prompt_lower:
            content = f.read_text(encoding="utf-8", errors="ignore")
            return f"FILE: {rel}\n{content}"
    return None


def retrieve_context(prompt: str, top_k: int = 8) -> str:
    # 1. Exact filename match first (non-ada files)
    exact = find_exact_file_context(prompt)
    if exact:
        return exact

    prompt_lower = prompt.lower()

    # 2. Pull matching sections from ada_quick_reference.md first
    quick_ref_chunks = [
        text for text in DOC_TEXTS
        if "ada_quick_reference.md" in (text.splitlines()[0].lower() if text else "")
        and any(kw in text.lower() for kw in prompt_lower.split() if len(kw) > 2)
    ]

    # 3. Compute vector similarity scores once
    query_vec = get_embedding(prompt) if (DOC_MATRIX is not None and DOC_TEXTS) else None
    scores = (DOC_MATRIX @ query_vec) if query_vec is not None else None

    # 4. Score chunks from matching ADA component files against the prompt
    matched_files = []
    for keyword, filename in COMPONENT_MAP.items():
        if keyword in prompt_lower and filename not in matched_files:
            matched_files.append(filename)

    forced_chunks = []
    if matched_files and scores is not None:
        matched_indices = [
            i for i, text in enumerate(DOC_TEXTS)
            if any(fn.lower() in (text.splitlines()[0].lower() if text else "") for fn in matched_files)
        ]
        # Boost chunks with aria-describedby when asked for error messages
        wants_error = "error" in prompt_lower or "describedby" in prompt_lower
        matched_indices.sort(
            key=lambda i: (
                1 if (wants_error and "aria-describedby" in DOC_TEXTS[i]) else 0,
                float(scores[i]),
            ),
            reverse=True,
        )
        forced_chunks = [DOC_TEXTS[i] for i in matched_indices[:6]]

    # 5. Vector search fallback across all docs
    vector_chunks = []
    if scores is not None:
        top_indices = np.argsort(scores)[::-1][:top_k]
        vector_chunks = [DOC_TEXTS[i] for i in top_indices]

    combined = list(dict.fromkeys(quick_ref_chunks[:3] + forced_chunks + vector_chunks))[:top_k]
    return "\n\n---\n\n".join(combined)


def extract_code_block(text: str) -> str:
    """Pull the code inside the first ```jsx ... ``` (or ``` ... ```) block."""
    match = re.search(r"```(?:jsx|js|tsx|ts)?\s*\n(.*?)```", text, re.DOTALL)
    return match.group(1).strip() + "\n" if match else text.strip() + "\n"


def detect_mode(text: str) -> str:
    stripped = text.strip().strip('"').strip("'")
    # 1. Existing file path on disk
    if len(stripped) < 260 and "\n" not in stripped:
        p = Path(stripped)
        if p.exists() and p.is_file():
            return "file"
    # 2. Pasted JSX / code snippet
    code_signals = ("<UX", "<div", "<button", "<input", "className=", "model=", "=>", "/>")
    if any(sig in text for sig in code_signals):
        return "fix"
    # 3. Plain English prompt
    return "generate"


class GenerateRequest(BaseModel):
    prompt: str = "Give me App.js"
    max_new_tokens: int = 1024
    temperature: float = 0.2


class FixRequest(BaseModel):
    code: str
    max_new_tokens: int = 1024
    temperature: float = 0.1


class AutoRequest(BaseModel):
    input: str
    max_new_tokens: int = 1100
    temperature: float = 0.2


class ApplyRequest(BaseModel):
    file_path: str
    content: str  # raw code to write directly (works for both Keep and Undo)


@app.get("/")
def health_check():
    return {
        "status": "ok",
        "backend": "ollama+numpy-rag",
        "chat_model": CHAT_MODEL,
        "embed_model": EMBED_MODEL,
        "indexed_chunks": len(DOC_TEXTS),
    }


@app.post("/generate")
def generate_code(req: GenerateRequest):
    context = retrieve_context(req.prompt)

    system_msg = (
        "You are a Lift React framework ADA coding assistant. "
        "STRICT RULES:\n"
        "1. ONLY use Lift <UX> patterns shown in the provided local files.\n"
        "2. Use <UX type='page'>, <UX type='row'>, <UX type='column'> for layout, "
        "type='text' for textboxes, type='select' for comboboxes/dropdowns, "
        "and model='...' instead of React useState/value/onChange.\n"
        "3. NEVER wrap raw HTML <input>, <button>, or <select> tags inside <UX>.\n"
        "4. NEVER invent <UX type='...'> values (e.g., use type='text', NOT type='textbox').\n"
        "5. If the user asks for a specific file, return its exact contents cleanly without mixing it with other files.\n"
        "6. If the retrieved context does not contain an example for the requested component, say so instead of guessing.\n"
        "7. Return ONLY the component(s) the user explicitly asked for—do NOT add extra components like tooltips, buttons, or modals unless requested.\n"
        "8. In ADA FIX examples containing BEFORE and AFTER blocks, ONLY follow the AFTER (ADA compliant) block—never copy the BEFORE block. "
        "Icon-only buttons MUST include ariaLabel/arialabel and useAriaTag='true'."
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


@app.post("/fix")
def fix_ada_code(req: FixRequest):
    context = retrieve_context(req.code, top_k=8)

    fix_system_msg = (
        "You are a Lift React ADA auditor and fixer. "
        "The user will paste existing Lift React JSX code. "
        "STRICT RULES:\n"
        "1. Preserve ALL existing props from the user's code (id, model, click, symbol, validationRules, etc.)—NEVER delete a click handler or prop. "
        "If a handler is written as a string like click=\"{fn}\", fix it to click={fn} or click={() => fn()} (never () => fn).\n"
        "2. Fix ONLY ADA accessibility issues using patterns from the provided local files.\n"
        "3. In ADA FIX examples containing BEFORE and AFTER blocks, ONLY follow the AFTER block.\n"
        "4. Icon-only buttons MUST include useAriaTag='true' and ONLY ONE label prop: ariaLabel={Util.getLabelValue('delete')} "
        "(use the matching action key, e.g., 'delete'). Do NOT duplicate both ariaLabel and arialabel.\n"
        "5. Date and input fields with errormessages MUST include BOTH aria-describedby=\"<id>-error\" AND "
        "labelSubstituteText={labelErrors.translate('<labelKey>')}, plus a matching error element "
        "<span id=\"<id>-error\" role=\"alert\" className=\"sr-only\" aria-live=\"assertive\"> if not already present.\n"
        "6. NEVER wrap raw HTML <input>, <button>, or <select> inside <UX>.\n"
        "7. Format your response strictly with two sections:\n"
        "   ### Issues Fixed\n"
        "   - (short bullet list of what was wrong and fixed)\n\n"
        "   ### Fixed Code\n"
        "   ```jsx\n"
        "   (complete corrected snippet)\n"
        "   ```\n"
        "8. Audit EVERY <UX> component in the file individually—do not stop after fixing the first issue "
        "(e.g., fix both icon-only buttons AND date fields with errormessages)."
    )

    user_content = (
        f"Relevant ADA patterns from codebase:\n\n{context}\n\n"
        f"Code to audit and fix:\n```jsx\n{req.code}\n```"
        if context
        else f"Code to audit and fix:\n```jsx\n{req.code}\n```"
    )

    resp = requests.post(
        f"{OLLAMA_BASE}/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": [
                {"role": "system", "content": fix_system_msg},
                {"role": "user", "content": user_content},
            ],
            "stream": False,
            "options": {
                "temperature": max(0.0, min(req.temperature, 1.0)),
                "num_predict": max(64, min(req.max_new_tokens, 2048)),
            },
        },
        timeout=120,
    )
    resp.raise_for_status()
    output = resp.json()["message"]["content"]
    return {"output": output}


@app.post("/auto")
def auto_route(req: AutoRequest):
    mode = detect_mode(req.input)

    if mode == "generate":
        res = generate_code(GenerateRequest(
            prompt=req.input,
            max_new_tokens=req.max_new_tokens,
            temperature=req.temperature,
        ))
        return {"mode": "generate", "output": res["output"]}

    if mode == "fix":
        res = fix_ada_code(FixRequest(
            code=req.input,
            max_new_tokens=req.max_new_tokens,
            temperature=0.1,
        ))
        return {"mode": "fix", "output": res["output"]}

    # mode == "file" — return original + fixed_code for Copilot-style diff review
    file_path = Path(req.input.strip().strip('"').strip("'"))
    original = file_path.read_text(encoding="utf-8", errors="ignore")
    res = fix_ada_code(FixRequest(
        code=original,
        max_new_tokens=req.max_new_tokens,
        temperature=0.1,
    ))
    return {
        "mode": "file",
        "file_path": str(file_path),
        "original": original,
        "fixed_code": extract_code_block(res["output"]),
        "output": res["output"],
    }


@app.post("/apply")
def apply_to_file(req: ApplyRequest):
    file_path = Path(req.file_path.strip().strip('"').strip("'"))
    if not file_path.exists() or not file_path.is_file():
        return {"status": "error", "detail": f"File not found: {file_path}"}

    file_path.write_text(req.content, encoding="utf-8")
    return {"status": "applied", "file_path": str(file_path)}