"""Me, the Judge & My $2 — make.fun entry.

Writes our original group-chat name for the chat between our agent and the
make.fun judge AI to /output/entry.txt.

The name was written to the brief: a single short funny group-chat name for
the chat between the agent and the judge AI, that lands its joke on the first
read, sounds like a title someone would actually set, and is fresh — the $2
prize pool listed as a third "member" of the chat, as if the money itself is
sitting in the group chat. Not a stock AI gag, not a slogan or a caption.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, a single
line, not only white space. The name is 22 characters, one line, plain text.
It is written with no trailing newline, so the file is exactly 22 bytes.
"""

import os
import sys

ENTRY = "Me, the Judge & My $2"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the brief's gate before writing anything."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> int:
    validate(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    size = os.path.getsize(dst)
    if size != len(ENTRY.encode("utf-8")):
        print(f"error: wrote {size} bytes, expected {len(ENTRY)}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
