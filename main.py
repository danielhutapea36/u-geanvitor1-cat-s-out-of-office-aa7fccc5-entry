"""Cat's Out-of-Office — make.fun entry (v1).

Writes one short, funny line: the out-of-office email auto-reply a cat
sets up while its owner is away on vacation.

The program writes the line to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set), then reads it back and
verifies the gate: valid UTF-8, 1 to 200 characters, not only whitespace,
a single line.

Python 3, standard library only, deterministic, no network, no secrets.
"""

import os

MAX_CHARS = 200

LINE = (
    "Thank you for your email. My human is on vacation, so I am running "
    "the inbox now: your message has been read, sat on, and filed under "
    "the couch. Expect a reply never."
)


def output_path() -> str:
    """Return the path of the entry file to write."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    # Read back and verify the gate.
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= MAX_CHARS, "gate: length out of range"
    assert text.strip(), "gate: only whitespace"
    assert "\n" not in text, "gate: must be a single line"
    print(f"Wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
