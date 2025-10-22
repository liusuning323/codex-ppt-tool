"""Transform structured documents into slide and script plans."""

from __future__ import annotations

import re
from typing import Iterable, List

from .models import Document, ScriptEntry, Section, SlideContent

_MAX_BULLETS = 5


def plan_slides(document: Document) -> List[SlideContent]:
    """Generate a list of slide descriptors for the presentation."""

    slides: List[SlideContent] = []

    intro_summary = _summarize_text(document.introduction, max_sentences=2)
    title_body = intro_summary[0] if intro_summary else ""
    slides.append(
        SlideContent(
            title=document.title,
            body=title_body,
            notes=(" ".join(intro_summary) if intro_summary else "Introduce the research focus and its "
                   "academic relevance."),
        )
    )

    if document.sections:
        outline_points = [section.title for section in document.sections if section.level <= 2]
        outline_notes = (
            "Provide the agenda for the talk, covering "
            + ", ".join(outline_points)
            if outline_points
            else "Preview the structure of the presentation."
        )
        slides.append(
            SlideContent(
                title="Outline",
                bullets=outline_points[:_MAX_BULLETS],
                notes=outline_notes,
            )
        )

    for section in document.sections:
        section_summary = _summarize_text(section.text(), max_sentences=_MAX_BULLETS)
        if not section_summary:
            continue
        notes = " ".join(section_summary)
        slides.append(
            SlideContent(
                title=_normalize_heading(section.title),
                bullets=section_summary[:_MAX_BULLETS],
                notes=notes,
            )
        )

    if document.sections:
        conclusion_candidates = [
            section for section in document.sections if re.search(r"conclusion|summary|future", section.title, re.I)
        ]
        if conclusion_candidates:
            conclusion_section = conclusion_candidates[-1]
            summary_points = _summarize_text(conclusion_section.text(), max_sentences=4)
            if summary_points:
                slides.append(
                    SlideContent(
                        title=_normalize_heading(conclusion_section.title),
                        bullets=summary_points,
                        notes="Highlight the key takeaways and next steps.",
                    )
                )
        else:
            key_takeaways = _collect_key_points(document.sections)
            if key_takeaways:
                slides.append(
                    SlideContent(
                        title="Key Takeaways",
                        bullets=key_takeaways,
                        notes="Conclude by reinforcing the most important findings and implications.",
                    )
                )

    return slides


def plan_script(slides: List[SlideContent]) -> List[ScriptEntry]:
    """Create speaker notes aligned with the generated slides."""

    script: List[ScriptEntry] = []
    for idx, slide in enumerate(slides, start=1):
        narrative = slide.notes or _default_notes(slide)
        script.append(ScriptEntry(slide_number=idx, title=slide.title, narrative=narrative.strip()))
    return script


def _summarize_text(text: str, max_sentences: int) -> List[str]:
    sentences = _extract_sentences(text)
    return sentences[:max_sentences]


def _collect_key_points(sections: Iterable[Section]) -> List[str]:
    points: List[str] = []
    for section in sections:
        if len(points) >= _MAX_BULLETS:
            break
        sentences = _summarize_text(section.text(), max_sentences=1)
        if sentences:
            points.append(sentences[0])
    return points[:_MAX_BULLETS]


def _extract_sentences(text: str) -> List[str]:
    if not text:
        return []
    segments = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences: List[str] = []
    for segment in segments:
        normalized = segment.strip()
        if not normalized:
            continue
        sentences.append(normalized)
    return sentences


def _normalize_heading(title: str) -> str:
    """Apply lightweight normalization to section headings."""

    cleaned = title.strip()
    if not cleaned:
        return "Untitled Section"
    return cleaned[0].upper() + cleaned[1:]


def _default_notes(slide: SlideContent) -> str:
    if slide.body and slide.bullets:
        return f"Discuss {slide.body} and elaborate on: " + ", ".join(slide.bullets)
    if slide.bullets:
        return "Discuss: " + ", ".join(slide.bullets)
    if slide.body:
        return slide.body
    return "Introduce the slide and explain its relevance to the research narrative."


__all__ = ["plan_slides", "plan_script"]
