# Codex PPT Tool

A lightweight command-line utility that converts research documents written in Markdown or
plain text into academic-style presentation decks (PowerPoint) and accompanying speaking
scripts.

## Features

- Automatically detects document structure from Markdown headings.
- Generates a slide deck with title, outline, section, and conclusion slides.
- Produces a speaker script that mirrors the slide order for easy rehearsals.
- Configurable bullet density per slide.

## Installation

1. Ensure you have Python 3.10 or later.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m ppt_tool.cli path/to/document.md \
    --pptx output/presentation.pptx \
    --script output/script.md
```

Arguments:

- `input`: Path to the source Markdown or plain-text document.
- `--pptx`: Optional path for the generated PowerPoint file. Defaults to the same name as
  the input with a `.pptx` extension.
- `--script`: Optional path for the generated speaking script in Markdown. Defaults to the
  input name with `_script.md` appended.
- `--max-bullets`: Maximum bullet points per slide (default: 5).

## Output

Running the command produces:

- A `.pptx` file containing a slide deck with introductory, outline, and section slides.
- A Markdown script summarizing the narrative for each slide.

## Development

To run the CLI from source without installation:

```bash
python -m ppt_tool.cli examples/paper.md
```

Contributions and extensions (e.g., PDF ingestion, advanced summarisation) are welcome.
