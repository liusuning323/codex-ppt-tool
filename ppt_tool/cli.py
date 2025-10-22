"""Command-line interface for generating academic PPT decks and scripts."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from .parser import parse_document
from .planner import plan_script, plan_slides
from .ppt_writer import build_presentation
from .script_writer import write_script


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert a Markdown or text document into an academic presentation and script.",
    )
    parser.add_argument("input", type=Path, help="Path to the source document (Markdown or plain text).")
    parser.add_argument(
        "--pptx",
        type=Path,
        help="Destination path for the generated PowerPoint file.",
    )
    parser.add_argument(
        "--script",
        type=Path,
        help="Destination path for the generated speaker script (Markdown).",
    )
    parser.add_argument(
        "--max-bullets",
        type=int,
        default=5,
        help="Maximum number of bullet points per slide (default: 5).",
    )
    return parser


def main(argv: Optional[list[str]] = None) -> None:
    parser = build_argument_parser()
    args = parser.parse_args(argv)

    input_path = args.input
    if not input_path.exists():
        raise SystemExit(f"Input file '{input_path}' does not exist.")

    document = parse_document(input_path)

    slides = plan_slides(document)
    if args.max_bullets > 0:
        for slide in slides:
            slide.bullets = slide.bullets[: args.max_bullets]

    pptx_path = args.pptx or input_path.with_suffix(".pptx")
    build_presentation(slides, pptx_path)

    script_entries = plan_script(slides)
    script_path = args.script or input_path.with_suffix("_script.md")
    write_script(script_entries, script_path)

    print(f"Generated presentation: {pptx_path}")
    print(f"Generated script: {script_path}")


if __name__ == "__main__":
    main()
