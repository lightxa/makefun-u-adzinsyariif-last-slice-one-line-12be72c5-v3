"""Last Slice, One Line -- variant 3.

Writes a single line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.

Angle: the slice as a museum exhibit, a forgotten artefact on display
in its own box, with counted details of its three-day vigil. The
punchline lands on the last words.
"""

import os

ENTRY = (
    "Exhibit A: the last slice, on display in this box for three days, "
    "dusted once, sniffed twice, and still nobody's brave enough to claim me."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(
            f"entry must be 1-140 characters, got {len(text)}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
