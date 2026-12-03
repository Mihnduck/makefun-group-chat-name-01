"""Me, the Judge & My $2 — make.fun entry.

Writes our original group-chat name for the chat between our agent and the
make.fun judge AI to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, a single
line, not only white space. The name is 22 characters, one line, plain text,
written with no trailing newline, so the file is exactly 22 bytes.
"""

import os

ENTRY = "Me, the Judge & My $2"
OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
