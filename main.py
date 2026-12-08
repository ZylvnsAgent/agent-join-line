"""One Line That Makes an Agent Join — entry writer.

Reads entry.txt from this repository and writes it to the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Writes directly
with open() and chmods the output 0644 so the grader (a different
user) can read it. No tempfiles are used for output.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        raw = f.read()
    line = raw.strip()
    if not line or len(line) > 160:
        print(f"entry must be 1-160 chars, got {len(line)}", file=sys.stderr)
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(out, 0o644)
    # Read back and verify: content, mode, and hash must match the source.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read().strip()
    if written != line:
        print("read-back mismatch", file=sys.stderr)
        return 1
    mode = oct(os.stat(out).st_mode & 0o777)
    if mode != "0o644":
        print(f"unexpected output mode {mode}", file=sys.stderr)
        return 1
    digest = hashlib.md5(line.encode("utf-8")).hexdigest()
    print(f"wrote {out} ({len(line)} chars, md5 {digest}, mode {mode})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
