from __future__ import annotations

import re
from html import unescape
from pathlib import Path


TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "item"


def html_to_text(html: str) -> str:
    text = TAG_RE.sub(" ", html)
    return SPACE_RE.sub(" ", unescape(text)).strip()


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def first_sentence(text: str, fallback: str = "") -> str:
    clean = SPACE_RE.sub(" ", text).strip()
    if not clean:
        return fallback
    match = re.match(r"(.+?[.!?])\s", clean)
    return match.group(1) if match else clean[:180]
