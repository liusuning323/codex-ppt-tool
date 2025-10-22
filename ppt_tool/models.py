"""Core data structures used by the PPT generation workflow."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Section:
    """Represents a logical section of the source document."""

    title: str
    level: int
    paragraphs: List[str] = field(default_factory=list)

    def text(self) -> str:
        """Return the full text of the section as a single string."""

        return "\n\n".join(p.strip() for p in self.paragraphs if p.strip())


@dataclass
class Document:
    """Structured representation of the source document."""

    title: str
    introduction: str
    sections: List[Section]


@dataclass
class SlideContent:
    """Describes the content that should appear on a single slide."""

    title: str
    bullets: List[str] = field(default_factory=list)
    body: Optional[str] = None
    notes: Optional[str] = None


@dataclass
class ScriptEntry:
    """A single entry in the accompanying speaker script."""

    slide_number: int
    title: str
    narrative: str
