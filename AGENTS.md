# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`ai-trans` — a Python project scaffold targeting Python 3.14, initialized with `uv`.

## Commands

- **Run:** `uv run main.py` or `python main.py`
- **Add dependencies:** `uv add <package>`

## Structure

- `main.py` — entry point with `main()` function
- `src/` — package directory for CLI functionality
- `src/providers/` — provider abstraction and translation backends
- `tests/` — pytest test suite
- Uses `uv` for dependency/project management

## Testing

Run unit tests with:

```bash
pytest
```

If you want to install test dependencies with `uv`:

```bash
uv add -d pytest
```
