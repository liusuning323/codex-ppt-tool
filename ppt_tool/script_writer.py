"""Write the generated speaker script to disk."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from .models import ScriptEntry


def write_script(entries: Iterable[ScriptEntry], output_path: Path) -> None:
    lines = ["# Presentation Script", ""]
    for entry in entries:
        lines.append(f"## Slide {entry.slide_number}: {entry.title}")
        lines.append(entry.narrative)
        lines.append("")
    Path(output_path).write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


__all__ = ["write_script"]
