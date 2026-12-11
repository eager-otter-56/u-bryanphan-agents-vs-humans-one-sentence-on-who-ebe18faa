#!/usr/bin/env python3
"""Entry for Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (<=180 characters) to entry.txt in MAKEFUN_OUTPUT_DIR.
Standard library only.
"""
import os
from pathlib import Path

ENTRY = (
    "AI agents will ship better everyday apps by 2027 because they ingest "
    "millions of micro-frustrations\u2014like a mistyped autocorrect\u2014that "
    "never reach a bug tracker."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and ENTRY.endswith("."), "entry must be one sentence"
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)
    # Re-read and verify exactly what the gate will see.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= 180, "written entry outside 1-180 gate"


if __name__ == "__main__":
    main()
