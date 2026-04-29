from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable, Mapping, Any


def write_json(path: str | Path, data: Any) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")
    return p


def write_csv(path: str | Path, rows: Iterable[Mapping[str, Any]]) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    rows = list(rows)
    fieldnames = list(rows[0].keys()) if rows else []
    with p.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return p


def kv_markdown(title: str, data: Mapping[str, Any]) -> str:
    lines = [f"# {title}", ""]
    for key, value in data.items():
        label = key.replace("_", " ").title()
        if isinstance(value, list):
            lines.append(f"## {label}")
            lines.extend([f"- {item}" for item in value] or ["- None"])
            lines.append("")
        elif isinstance(value, dict):
            lines.append(f"## {label}")
            for k, v in value.items():
                lines.append(f"- **{k.replace('_', ' ').title()}:** {v}")
            lines.append("")
        else:
            lines.append(f"**{label}:** {value}")
            lines.append("")
    return "\n".join(lines).strip() + "\n"


def write_markdown(path: str | Path, title: str, data: Mapping[str, Any]) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(kv_markdown(title, data), encoding="utf-8")
    return p
