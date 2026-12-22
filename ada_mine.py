"""Mine ADA/accessibility knowledge from a Lift-framework repo (e.g. ufacts-ui).

Two sources become retrieval records in ada_knowledge.jsonl:
  1. FIX PAIRS   - hunks from git commits whose message mentions ADA/a11y/aria/508.
                   These are real before -> after examples written by developers.
  2. GOOD PATTERNS - current <UX type="..."> elements that already carry ADA props
                   (ariaLabelText, aria-*, role, tabIndex ...), grouped by UX type.

Usage:
    python ada_mine.py <path-to-ufacts-ui> [--max-commits 400]
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

OUT = Path("ada_knowledge.jsonl")
ADA_MSG = re.compile(r"\b(ada|a11y|accessib\w*|aria|508|wcag|screen ?reader)\b", re.I)
ADA_PROP = re.compile(r"(ariaLabelText|ariaLabel|aria-[a-z]+|\brole=|tabIndex|ariaRequired)")
UX_TYPE = re.compile(r"<UX\b[^>]*?\btype=[\"']([A-Za-z]+)[\"']")
SKIP_TYPES = {"column", "row", "para", "section", "lineBreak", "page", "card"}  # layout noise


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True,
        encoding="utf-8", errors="ignore", check=True,
    ).stdout


def mine_fix_pairs(repo: Path, max_commits: int):
    """One `git log -p` pass. A hunk qualifies when its +/- lines touch ADA props,
    whatever the commit message says (most ADA work is not labelled as such)."""
    out = git(repo, "log", "--no-merges", f"-n{max_commits}", "-U6",
              "--format=@@COMMIT %H%x09%s", "-p", "--", "*.jsx")
    for block in out.split("@@COMMIT ")[1:]:
        head, _, diff = block.partition("\n")
        sha, _, subject = head.partition("\t")
        for file_diff in re.split(r"(?m)^diff --git ", diff)[1:]:
            path = re.search(r"b/(.+)", file_diff.splitlines()[0]).group(1)
            for hunk in re.split(r"(?m)^@@.*@@.*\n", file_diff)[1:]:
                lines = hunk.splitlines()
                changed = "\n".join(l for l in lines if l[:1] in "+-" and l[:3] not in ("+++", "---"))
                if not ADA_PROP.search(changed) or len(hunk) > 4000:
                    continue
                before = "\n".join(l[1:] for l in lines if l[:1] in " -")
                after = "\n".join(l[1:] for l in lines if l[:1] in " +")
                if before == after:
                    continue
                types = sorted(set(UX_TYPE.findall(before + after)) - SKIP_TYPES)
                yield {"kind": "fix_pair", "commit": sha[:10], "message": subject, "file": path,
                       "ux_types": types, "before": before, "after": after}


def extract_ux_elements(source: str):
    """Yield (type, snippet) for each opening <UX ...> tag (multi-line aware)."""
    for m in re.finditer(r"<UX\b", source):
        depth, i, in_str = 0, m.start(), None
        while i < len(source):
            c = source[i]
            if in_str:
                if c == in_str and source[i - 1] != "\\":
                    in_str = None
            elif c in "\"'`":
                in_str = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif c == ">" and depth == 0:
                break
            i += 1
        snippet = source[m.start(): i + 1]
        t = UX_TYPE.search(snippet)
        if t and len(snippet) < 1500:
            yield t.group(1), snippet


def mine_good_patterns(repo: Path, per_type_cap: int = 25):
    counts: dict[str, int] = {}
    for f in repo.rglob("*.jsx"):
        if "node_modules" in f.parts:
            continue
        src = f.read_text(encoding="utf-8", errors="ignore")
        if not ADA_PROP.search(src):
            continue
        for t, snippet in extract_ux_elements(src):
            if t in SKIP_TYPES or not ADA_PROP.search(snippet):
                continue
            if counts.get(t, 0) >= per_type_cap:
                continue
            counts[t] = counts.get(t, 0) + 1
            yield {"kind": "good_pattern", "file": str(f.relative_to(repo)),
                   "ux_types": [t], "after": snippet}


def export_to_data(records, data_dir: Path = Path("data/ada")):
    """Write one readable markdown file per UX type so ingest.py can embed it with the rest of data/.
    File names are prefixed 'ada_' so they never collide with the filename-match shortcut in api.py."""
    data_dir.mkdir(parents=True, exist_ok=True)
    for old in data_dir.glob("ada_*.md"):
        old.unlink()
    by_type: dict[str, list[dict]] = {}
    seen = set()
    caps = {"fix_pair": 40, "good_pattern": 20}  # per UX type; records arrive newest-first
    used: dict[tuple, int] = {}
    for r in records:
        key = (r["kind"], " ".join(r["after"].split()))
        if key in seen or len(r.get("before", "")) + len(r["after"]) > 2500:
            continue  # exact duplicate or oversized hunk = noise
        seen.add(key)
        for t in r["ux_types"]:  # untyped hunks (general/html/formatter) are skipped
            if used.get((t, r["kind"]), 0) < caps[r["kind"]]:
                used[(t, r["kind"])] = used.get((t, r["kind"]), 0) + 1
                by_type.setdefault(t, []).append(r)
    for t, recs in by_type.items():
        parts = [f"# ADA examples for Lift <UX type=\"{t}\">"]
        for r in recs:
            if r["kind"] == "fix_pair":
                parts.append(f"## ADA FIX ({t}) from {r['file']}\nBEFORE:\n```jsx\n{r['before']}\n```\nAFTER (ADA compliant):\n```jsx\n{r['after']}\n```")
            else:
                parts.append(f"## ADA COMPLIANT PATTERN ({t}) from {r['file']}\n```jsx\n{r['after']}\n```")
        (data_dir / f"ada_{t}.md").write_text("\n\n---\n\n".join(parts), encoding="utf-8")
    print(f"Exported {len(by_type)} files to {data_dir}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--max-commits", type=int, default=400)
    args = ap.parse_args()
    repo = Path(args.repo)

    records = list(mine_fix_pairs(repo, args.max_commits)) + list(mine_good_patterns(repo))
    with OUT.open("w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    export_to_data(records)
    kinds = {}
    for r in records:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    print(f"Wrote {len(records)} records to {OUT}: {kinds}")


if __name__ == "__main__":
    main()
