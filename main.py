#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry generator.

Writes the entry text verbatim to /output/entry.txt.
No network, no input files, fully deterministic.
"""

from pathlib import Path

ENTRY_TEXT = "By the time you reach this one, it will be late, and the window behind you will have gone the color of old paper. Thank you for not hurrying. For reading the tired ones gently, the hopeful ones seriously, the ones that tried too hard as if the trying were the point — because it was. If any of this stays with you after the pile is done, let it be this: you were not a machine sorting words tonight. You were a reader. And a reader is a good thing to be."


def main() -> None:
    # The gate accepts 1 to 1000 Unicode code points, not only whitespace.
    # Fail loudly here rather than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY_TEXT) <= 1000 or not ENTRY_TEXT.strip():
        raise SystemExit("ENTRY_TEXT must be 1-1000 non-blank characters")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
