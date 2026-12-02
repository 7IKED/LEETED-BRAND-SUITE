"""DkZ JARVIS · snippets.py · Fusion der Snippet-Pipeline in Jarvis.

Jede Äußerung wird kategorisiert (Task/Talk/Meeting/Notes/UseCases/Ideen)
und als Markdown-Snippet mit Förmlichkeits-Header abgelegt — genau das
Prinzip aus dem DkZ-Ökosystem, in den Ivanov-Jarvis eingebaut.
Regelbasiert (Fragezeichen = Task usw.); optional Embedding-Routing später.
"""
from __future__ import annotations
import re, time
from datetime import datetime
from pathlib import Path
from .config import SNIPPETS

RULES = [
    ("Task",     [r"\?\s*$", r"\b(mach|erledige|todo|aufgabe|bitte|erinnere|plane|setze|installier|deploy)\b"]),
    ("Meeting",  [r"\b(meeting|termin|call|besprechung|zoom|kalender)\b"]),
    ("Ideen",    [r"\b(idee|könnte man|was wäre wenn|vielleicht|konzept|vision)\b"]),
    ("UseCases", [r"\b(use ?case|anwendungsfall|szenario|workflow|ablauf)\b"]),
    ("Notes",    [r"\b(notiz|merke|wichtig|info|fakt)\b"]),
]


def classify(text: str) -> str:
    t = text.strip().lower()
    for cat, pats in RULES:
        if any(re.search(p, t) for p in pats):
            return cat
    return "Talk"   # Default: normales Gespräch


def _slug(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())[:40]
    return re.sub(r"\s+", "-", s).strip("-") or "snippet"


def save_snippet(text: str, source: str = "voice", tags: list[str] | None = None) -> dict:
    cat = classify(text)
    ts = datetime.now()
    fname = f"{ts:%Y%m%d-%H%M%S}_{_slug(text)}.md"
    path = SNIPPETS / cat / fname
    front = (
        "---\n"
        f"kategorie: {cat}\n"
        f"quelle: {source}\n"
        f"erstellt: {ts.isoformat()}\n"
        f"tags: [{', '.join(tags or [])}]\n"
        "projekt: DkZ-JARVIS\n"
        "---\n\n"
    )
    path.write_text(front + text.strip() + "\n", encoding="utf-8")
    return {"kategorie": cat, "datei": str(path), "text": text.strip()}


def recent(limit: int = 20) -> list[dict]:
    items = []
    for cat_dir in SNIPPETS.iterdir():
        if not cat_dir.is_dir():
            continue
        for f in cat_dir.glob("*.md"):
            items.append({"kategorie": cat_dir.name, "datei": f.name,
                          "mtime": f.stat().st_mtime,
                          "vorschau": _preview(f)})
    items.sort(key=lambda x: x["mtime"], reverse=True)
    return items[:limit]


def _preview(f: Path) -> str:
    try:
        body = f.read_text(encoding="utf-8").split("---\n\n", 1)[-1]
        return body.strip().replace("\n", " ")[:80]
    except Exception:
        return ""
