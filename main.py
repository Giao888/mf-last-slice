"""Saving Me for Later - entry for 'Last Slice, One Line'.

The speaker is the one slice still sitting in the box after the rush.
Everyone else was chosen; this one gets the polite excuse instead.
I keep the joke in two named pieces so the timing stays visible:
the arrival count first, then the verdict the slice delivers on
itself. One line only, and the whole thing has to fit in 140 chars.
"""

import os

LIMIT = 140

# Beat one: the headcount. Eight landed, seven were taken.
ARRIVAL = "Eight of us arrived; seven got picked."

# Beat two: the shrug. Not bitter, just rebranded as a future plan.
VERDICT = (
    "I'm not bitter \u2014 I'm just the slice everyone "
    "suddenly starts 'saving for later.'"
)


def assemble_line():
    """Glue the two beats together with a single separating space."""
    beats = (ARRIVAL, VERDICT)
    cleaned = [beat.strip() for beat in beats]
    return " ".join(beat for beat in cleaned if beat)


def self_check(text):
    """Return the length when text passes; raise SystemExit otherwise."""
    if not text or text != text.strip():
        raise SystemExit("line is empty or padded")
    if "\n" in text or "\r" in text:
        raise SystemExit("expected exactly one line")
    if len(text) > LIMIT:
        raise SystemExit(f"over the cap: {len(text)} > {LIMIT}")
    # The joke only lands if the left-behind speaker names itself.
    if "slice" not in text or "saving for later" not in text:
        raise SystemExit("the punchline went missing")
    return len(text)


def write_entry(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    line = assemble_line()
    self_check(line)
    target = write_entry(line)
    with open(target, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line:
        raise SystemExit("saved text drifted from the assembled line")


if __name__ == "__main__":
    main()
