# ai-trans

A small translation CLI scaffold built with `uv`.

## Usage

Translate a file with the default `deepseek` provider:

```bash
uv run main.py --input raw.md --provider deepseek
```

This writes the translated output to `raw-cn.md` by default.

### Options

- `--input` / `-i`: required input file path
- `--provider` / `-p`: translation provider name (default: `deepseek`)
- `--model` / `-m`: optional provider model name
- `--output` / `-o`: optional output file path

### Example

```bash
uv run main.py --input raw.md --provider deepseek --model gpt-zh
```

Output will be written to `raw-cn.md` unless `--output` is provided.

## Providers

- `deepseek` (stub provider)

You can extend `src/providers` to add real API-backed providers later.
