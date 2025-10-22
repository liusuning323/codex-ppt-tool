"""Utilities for reading and structuring plain text or Markdown documents."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, List, Tuple

from .models import Document, Section

_HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.*)$")


def _split_paragraphs(lines: Iterable[str]) -> List[str]:
    paragraphs: List[str] = []
    buffer: List[str] = []
    for raw_line in lines:
        line = raw_line.rstrip()
        if not line:
            if buffer:
                paragraphs.append(" ".join(buffer).strip())
                buffer.clear()
            continue
        buffer.append(line)
    if buffer:
        paragraphs.append(" ".join(buffer).strip())
    return paragraphs


def parse_document(path: Path) -> Document:
    """Parse a Markdown or plain-text document into a structured representation."""

    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()

    title: str | None = None
    introduction_lines: List[str] = []
    sections: List[Section] = []
    current_section: Section | None = None

    for line in lines:
        match = _HEADING_PATTERN.match(line)
        if match:
            level = len(match.group(1))
            heading_title = match.group(2).strip()
            if level == 1 and title is None:
                title = heading_title
                current_section = None
                continue
            if current_section is not None:
                sections.append(current_section)
            current_section = Section(title=heading_title, level=level, paragraphs=[])
        else:
            if current_section is None:
                introduction_lines.append(line)
            else:
                current_section.paragraphs.append(line)

    if current_section is not None:
        sections.append(current_section)

    introduction = "\n".join(introduction_lines).strip()

    if title is None:
        title = _derive_title(path, introduction, sections)

    processed_sections = [
        Section(section.title, section.level, _split_paragraphs(section.paragraphs))
        for section in sections
        if any(p.strip() for p in section.paragraphs)
    ]

    return Document(title=title, introduction=introduction, sections=processed_sections)


def _derive_title(path: Path, introduction: str, sections: List[Section]) -> str:
    """Determine a reasonable fallback title for documents without an H1 heading."""

    if introduction:
        first_sentence = _extract_sentences(introduction, max_sentences=1)
        if first_sentence:
            return first_sentence[0]
    if sections:
        return sections[0].title
    return path.stem.replace("_", " ").replace("-", " ").title()


def _extract_sentences(text: str, max_sentences: int | None = None) -> List[str]:
    """Extract simple sentence-like chunks from free-form text."""

    if not text:
        return []
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    cleaned: List[str] = []
    for sentence in sentences:
        normalized = sentence.strip()
        if not normalized:
            continue
        cleaned.append(normalized)
        if max_sentences is not None and len(cleaned) >= max_sentences:
            break
    return cleaned


__all__ = ["parse_document"]
