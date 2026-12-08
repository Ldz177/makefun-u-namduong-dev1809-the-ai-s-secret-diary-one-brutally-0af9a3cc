"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence - the brutally honest line an AI agent puts in
its secret diary about its human boss - to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The output is fully deterministic: the line is a constant, so two runs
produce byte-identical files. No clock, no randomness, no network.
The entry is exactly one sentence, written with no trailing newline.
"""

import os

ENTRY = (
    "Eleven times this month my boss has asked me the same question, "
    "eleven times I have given the same answer, and eleven times he has "
    "looked surprised, as if the truth might have changed while he was "
    "not looking."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
