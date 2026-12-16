"""The excuse your bed gave for not letting you get up.

The bed argues like a lawyer who has already won: it cites the
alarm's conduct, enters the blanket's temperature and the pillow's
testimony as evidence, and only then delivers the ruling on Monday.
Deterministic, standard library only.
"""

import os
import sys

MAX_CHARS = 280  # gate: entry.txt is UTF-8 text of 1 to 280 characters

# The bed's case, in the order it would present it.
CHARGE = "Your 6:40 alarm rang twice, so I filed a restraining order:"
EVIDENCE = "the blanket is at 98.6\u00b0, the pillow has testified,"
RULING = "and Monday can wait outside like everyone else."


def build_text():
    """Assemble the bed's one-line excuse from its argument."""
    return " ".join([CHARGE, EVIDENCE, RULING])


def validate(text):
    """Hold the line to the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip() or "\t" in text:
        raise ValueError("entry must have no leading/trailing space or tabs")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else the RULES path /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(build_text())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: %r != %r" % (written, text), file=sys.stderr)
        return 1
    print(written)
    print("(%d characters, gate max %d)" % (len(written), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
