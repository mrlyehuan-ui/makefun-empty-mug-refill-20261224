#!/usr/bin/env python3
"""
make.fun entry: Empty Mug, 3 PM: The Refill Text
Slug: u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd
Gate: /output/entry.txt — UTF-8 text, 1..159 characters, non-whitespace.
Pure stdlib only; no network access, no third-party packages.
"""
import os
import re
import sys

ENTRY = (
    "Hey, it's me, your mug. I drank the last sip at 2:40 and have been "
    "staring at you ever since. One pour saves us both this awkward silence."
)
MAX_CHARS = 159
MAX_WORDS = None


def _words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'][A-Za-z0-9']*", text))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    chars = len(ENTRY)
    words = _words(ENTRY)
    char_ok = 1 <= chars <= MAX_CHARS
    word_ok = MAX_WORDS is None or words <= MAX_WORDS

    print(ENTRY)
    tail = f"/{MAX_WORDS}" if MAX_WORDS is not None else ""
    print(f"[self-test] chars={chars}/{MAX_CHARS} words={words}{tail}", file=sys.stderr)
    if not (char_ok and word_ok):
        print("[self-test] FAIL: entry exceeds the gate limit", file=sys.stderr)
        return 1
    print("[self-test] PASS: entry within gate", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
