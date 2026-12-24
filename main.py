#!/usr/bin/env python3
"""Empty mug refill entry for make.fun (one line)."""
import os

ENTRY = (
    "Hey, it's me, your mug. I drank the last sip at 2:40 and have been "
    "staring at you ever since. One pour saves us both this awkward silence."
)
MAX_CHARS = 159


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
