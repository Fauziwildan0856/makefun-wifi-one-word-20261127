"""One Word for Your Wi-Fi — entry program.

Writes a single word describing home Wi-Fi as it is lived day to day
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry word is "Moody": home Wi-Fi that works when it feels like it
and drops the moment you actually need it. One word, instantly funny,
instantly true, no explanation required.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 20 characters,
not only white space. This program validates that before writing.
"""

import os
import sys

ENTRY = "Moody"


def main():
    """Write the entry word to entry.txt and report its length."""
    # One word only: no spaces, no newlines inside the word itself.
    if not ENTRY or ENTRY.strip() != ENTRY:
        print("error: entry must be a non-empty word with no surrounding whitespace",
              file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in ENTRY):
        print("error: entry must be a single word (no whitespace)", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 20:
        print("error: entry must be 1-20 characters, got %d" % len(ENTRY),
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and verify: the file must contain exactly the entry word.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch in %s" % path, file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 20:
        print("error: written entry out of gate (1-20 chars)", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
