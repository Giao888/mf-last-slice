"""Last Slice, One Line — a make.fun entry.

One line in the voice of the last slice of pizza left in the box that
nobody took. The cap is 140 characters, so the setup and the punch
share a single breath. The slice is not sad; it is sarcastic —
'saving for later' is the politest rejection in pizza history.
Writes the line to entry.txt.
"""
import os

CAP = 140
ARRIVAL = "Eight of us arrived; seven got picked."
VERDICT = "I'm not bitter — I'm just the slice everyone suddenly starts 'saving for later.'"


def build_line():
    """The setup and the punch, joined as one spoken line."""
    return f"{ARRIVAL} {VERDICT}"


def check_line(line):
    """Gate: a single line of at most CAP characters, slice's voice."""
    if len(line) > CAP:
        raise SystemExit(f"line too long: {len(line)} chars > {CAP}")
    if "\n" in line:
        raise SystemExit("one line means one line")
    if "slice" not in line:
        raise SystemExit("the slice has to speak for itself")


def main():
    line = build_line()
    check_line(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read it back: the file on disk is what the judge will hear.
    with open(path, encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("what was written is not the line")


if __name__ == "__main__":
    main()
