from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from src.providers import ProviderNotFoundError, get_provider


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Translate a file using a pluggable provider.")
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        required=True,
        help="Path to the input file to translate.",
    )
    parser.add_argument(
        "--provider",
        "-p",
        default="deepseek",
        help="Translation provider name (default: deepseek).",
    )
    parser.add_argument(
        "--model",
        "-m",
        default=None,
        help="Optional model name for the selected provider.",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=None,
        help="Optional output file path. Defaults to input filename with '-cn' before the extension.",
    )
    return parser.parse_args()


def compute_output_path(input_path: Path, output_path: Optional[Path] = None) -> Path:
    if output_path is not None:
        return output_path

    suffix = input_path.suffix
    stem = input_path.stem
    return input_path.with_name(f"{stem}-cn{suffix}")


def translate_file(
    input_path: Path,
    output_path: Path,
    provider_name: str,
    model: Optional[str],
) -> None:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    provider = get_provider(provider_name)
    content = input_path.read_text(encoding="utf-8")
    translated = provider.translate_text(content, model=model)
    output_path.write_text(translated, encoding="utf-8")

    print(f"Translated '{input_path}' -> '{output_path}' using provider '{provider_name}'.")


def cli() -> None:
    args = parse_args()
    output_path = compute_output_path(args.input, args.output)

    try:
        translate_file(
            args.input,
            output_path,
            provider_name=args.provider,
            model=args.model,
        )
    except ProviderNotFoundError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)
    except FileNotFoundError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        raise SystemExit(1)
