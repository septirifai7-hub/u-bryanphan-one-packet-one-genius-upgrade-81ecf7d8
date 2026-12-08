"""Yolk, Vinegar, Tonkotsu.

Craft: one real kitchen technique -- emulsifying raw egg yolk and
black vinegar into the dry soup base before the boiling water -- is
named precisely enough to cook tonight, then paid off sensorially:
thin broth becomes velvety, glossy tonkotsu with sharp, fragrant
depth. A chef recognises the trick; a food writer tastes the bowl.
"""

import os
from pathlib import Path

ENTRY = (
    "Emulsifying a raw egg yolk and black vinegar into the dry soup base "
    "before boiling water transforms thin broth into a velvety, glossy "
    "tonkotsu with sharp, fragrant depth."
)
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
