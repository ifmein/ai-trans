from pathlib import Path

from src.cli import compute_output_path, translate_file


def test_compute_output_path_default(tmp_path: Path) -> None:
    input_path = tmp_path / "raw.md"
    assert compute_output_path(input_path) == tmp_path / "raw-cn.md"


def test_compute_output_path_override(tmp_path: Path) -> None:
    input_path = tmp_path / "raw.md"
    output_path = tmp_path / "custom.md"
    assert compute_output_path(input_path, output_path) == output_path


def test_translate_file_writes_translated_output(tmp_path: Path) -> None:
    input_path = tmp_path / "raw.md"
    output_path = tmp_path / "raw-cn.md"
    input_path.write_text("Hello from raw file.\n", encoding="utf-8")

    translate_file(input_path, output_path, provider_name="deepseek", model="gpt-test")

    assert output_path.exists()
    output_text = output_path.read_text(encoding="utf-8")
    assert "[deepseek translation" in output_text
    assert "Hello from raw file." in output_text
    assert "model=gpt-test" in output_text


def test_translate_file_missing_input_raises(tmp_path: Path) -> None:
    input_path = tmp_path / "missing.md"
    output_path = tmp_path / "missing-cn.md"

    try:
        translate_file(input_path, output_path, provider_name="deepseek", model=None)
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError as exc:
        assert "Input file not found" in str(exc)
