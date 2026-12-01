"""Where Philm finds footage and puts output.

Nothing machine-specific is written into the code. Set these in your shell, or in a `.env`
file at the repository root (git-ignored). The shell wins over the file.
"""
from __future__ import annotations

import os
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"

SETTINGS = {
    "PHILM_MEDIA_ROOT": "footage archive (holds _proxies/, _cloud_catalog/, _embeddings/)",
    "PHILM_OUTPUT_DIR": "rendered cuts and cut sheets",
    "PHILM_SCRATCH_DIR": "temporary render segments",
}


def read_env_file(path: Path = ENV_FILE) -> dict[str, str]:
    """KEY=value lines. Stdlib only, so the `uv run --script` tools can use it too."""
    if not path.exists():
        return {}
    pairs = (line.split("=", 1) for line in path.read_text().splitlines()
             if "=" in line and not line.lstrip().startswith("#"))
    return {key.strip(): value.strip().strip("\"'") for key, value in pairs}


def resolve(name: str, value: str | None) -> Path:
    """Turn what was configured into a folder. `value` is None or "" when `name` is unset."""
    # TODO(human): decide what happens when nothing is configured, then return a Path.
    raise NotImplementedError("resolve() is not written yet")


def setting(name: str) -> Path:
    """The folder for one of SETTINGS."""
    return resolve(name, os.environ.get(name) or read_env_file().get(name))
