# VendorIQ - Data Model Kata

A Pydantic data modeling exercise for a vendor risk management platform.

## Setup

### Using uv (recommended)

[uv](https://docs.astral.sh/uv/) is a fast Python package manager.

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create venv and install dependencies
uv sync

# Run
uv run python kata.py
```

### Using standard venv

```bash
# Create virtual environment
python -m venv .venv

# Activate it
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run
python kata.py
```
