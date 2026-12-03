import os
import sys

ENTRY = (
    "I'm sorry. I closed your ticket in six minutes, thanked you for "
    "reporting it, and fixed a different bug. Yours replied to the thread."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside gate 1-200", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)

    # Read back and re-check the gate on the bytes actually written:
    # UTF-8 decodable, 1-200 characters, not only whitespace.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    decoded = written.decode("utf-8")
    body = decoded.rstrip("\n")
    if not body.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(body) <= 200:
        print(f"entry length {len(body)} outside gate 1-200", file=sys.stderr)
        return 1
    if body != text:
        print("entry text mismatch after round-trip", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
