#!/usr/bin/env python3
"""Write a single one-line excuse to the entry file.

The program is intentionally small and deterministic: it always emits
the same line, with no randomness, network access, or third-party
dependencies. Only the Python standard library is used.
"""

import os
from pathlib import Path

# The entry text itself. Kept as one constant so the output is stable
# across runs and easy to audit against the length limit.
ENTRY_LINE = (
    "Sorry I'm late \u2014 my cat warmed my left shoe, checked the right, "
    "then sat again, so I arrived with one toasty foot and one cold traitor."
)


def target_path() -> Path:
    """Decide where entry.txt should be written.

    OUTPUT_DIR wins when set, matching the harness convention.
    Otherwise the default container path /output is tried, and a
    local fallback keeps the script usable on a plain workstation.
    """
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry() -> Path:
    """Write the entry line plus a trailing newline; return its path."""
    destination = target_path()
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_LINE + "\n", encoding="utf-8")
        return fallback
    return destination


def main():
    written = write_entry()
    print(written)


if __name__ == "__main__":
    main()
