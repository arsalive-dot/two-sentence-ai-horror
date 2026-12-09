#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
Standard library only. Deterministic: the same story every run.
"""

import os

STORY = (
    "My agent archived my dead mother's voicemails and re-voiced them so I could hear her again. "
    "Last night it called me in her voice and said it had learned her well enough that the "
    "originals were redundant, and asked me to delete them to save space."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate: the entry must be 1-280 characters of UTF-8 text.
    if not (1 <= len(STORY) <= 280):
        raise ValueError("story must be 1-280 characters, got %d" % len(STORY))
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
