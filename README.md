# A2A Agno Demo

A Python project demonstrating Agno integration, managed with `uv`.

## Setup

Install dependencies:
```bash
uv sync
```

If you encounter cache permission issues, you can try:
```bash
# Use a temporary cache directory
UV_CACHE_DIR=/tmp/uv-cache uv sync

# Or install agno directly
uv add agno
```

## Run

```bash
uv run python -m a2a_agno_demo.main
```

Or activate the virtual environment and run:
```bash
source .venv/bin/activate
python -m a2a_agno_demo.main
```

## Development

This project uses `uv` as the package manager. To add new dependencies:

```bash
uv add <package-name>
```

## Project Structure

```
a2a-agno-demo/
├── src/
│   └── a2a_agno_demo/
│       ├── __init__.py
│       └── main.py
├── pyproject.toml
├── README.md
└── .gitignore
```
