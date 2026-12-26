#!/usr/bin/env python3
"""Writes one unsent text message to /output/entry.txt."""
import os

TEXT = (
    "dad i got the job, the one in jakarta i told you about before we "
    "stopped talking, and you're still the first person i wanted to tell."
)


def main():
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT.count(".") == 1 and TEXT.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
