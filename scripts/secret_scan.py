#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

PATTERNS = {
    "slack_token": re.compile(r"xox[baprs]-[A-Za-z0-9-]+"),
    "openai_or_generic_sk": re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    "openrouter": re.compile(r"sk-or-v1-[A-Za-z0-9_-]+"),
    "anthropic": re.compile(r"sk-ant-[A-Za-z0-9_-]+"),
    "clickup": re.compile(r"pk_[A-Za-z0-9_]{12,}"),
    "composio": re.compile(r"ak_[A-Za-z0-9_]{16,}"),
    "bearer_literal": re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}", re.I),
}
IGNORE_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", "dist", "build"}
TEXT_SUFFIXES = {".py", ".md", ".txt", ".toml", ".yml", ".yaml", ".json", ".example", ".csv", ".html", ".gitignore", ""}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file() and (path.suffix in TEXT_SUFFIXES or path.name == "Makefile"):
            yield path


def main(argv=None):
    root = Path(argv[0] if argv else ".").resolve()
    findings = []
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for name, pattern in PATTERNS.items():
            for match in pattern.finditer(text):
                findings.append((name, path.relative_to(root), match.start()))
    if findings:
        print("Secret-like patterns found:")
        for name, path, pos in findings:
            print(f"- {name}: {path} at offset {pos}")
        return 1
    print("No secret-like patterns found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
