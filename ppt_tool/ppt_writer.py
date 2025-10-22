"""Render planned slides into a PowerPoint presentation using python-pptx."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from pptx import Presentation
from pptx.util import Pt

from .models import SlideContent

_TITLE_LAYOUT = 0
_BULLET_LAYOUT = 1


def build_presentation(slides: Iterable[SlideContent], output_path: Path) -> None:
    presentation = Presentation()

    for index, content in enumerate(slides):
        if index == 0:
            slide_layout = presentation.slide_layouts[_TITLE_LAYOUT]
            slide = presentation.slides.add_slide(slide_layout)
            slide.shapes.title.text = content.title
            if len(slide.shapes.placeholders) > 1:
                subtitle = slide.shapes.placeholders[1]
                subtitle.text = content.body or ""
        else:
            slide_layout = presentation.slide_layouts[_BULLET_LAYOUT]
            slide = presentation.slides.add_slide(slide_layout)
            slide.shapes.title.text = content.title
            text_frame = slide.shapes.placeholders[1].text_frame
            text_frame.clear()
            if content.body:
                text_frame.text = content.body
            if content.bullets:
                if not text_frame.text:
                    text_frame.text = content.bullets[0]
                    bullets = content.bullets[1:]
                else:
                    bullets = content.bullets
                for bullet in bullets:
                    paragraph = text_frame.add_paragraph()
                    paragraph.text = bullet
                    paragraph.level = 0
                    paragraph.font.size = Pt(18)

    presentation.save(str(output_path))


__all__ = ["build_presentation"]
