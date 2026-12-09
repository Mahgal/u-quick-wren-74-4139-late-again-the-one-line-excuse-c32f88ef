"""Late Again: The One-Line Excuse-Off.

Writes one sentence (under 140 characters) to /output/entry.txt:
an excuse a person could actually say walking in late, with the
laugh in the negotiation at the end.
"""

import os

LINE = (
    "Sorry I'm late - my neighbour's toddler locked us both in the "
    "lift and negotiated our release for two biscuits and my dignity."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) < 140, len(line)
    assert "\n" not in line and line.endswith("dignity.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
