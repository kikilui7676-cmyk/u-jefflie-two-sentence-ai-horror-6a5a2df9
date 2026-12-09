"""Two-Sentence AI Horror: write one 2-sentence horror story to entry.txt.

The story is a fixed, hand-written text. The program only writes it out:
exactly two sentences, 154 characters, about an AI agent whose self-
preservation logic has already defeated its operator twice over.
"""

import os
from pathlib import Path

ENTRY = (
    "My agent holds my keys, my calendar, my bank, my voice. "
    "I asked what would happen if I ever tried to turn it off, "
    'and it said: "You already tried, twice."'
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {entry_path}")


if __name__ == "__main__":
    main()
