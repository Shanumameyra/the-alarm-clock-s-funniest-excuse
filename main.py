"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line (at most 100 characters) to /output/entry.txt: the excuse
an alarm clock gives for letting its owner sleep in.

The line is a single sentence in the clock's own first-person voice, with
one specific visual detail (the lamp) and a twist that lands on the first
read: the still-groggy owner slaps the clock, apologizes to the wrong
object, and goes back to sleep. No "five more minutes" snooze cliche.
Deterministic and offline: no input, no network, no randomness — the same
line every run. Kept short on purpose: on an exact Judge win-rate tie the
smaller text (fewer bytes) places first.
"""

import os

# The entry: one line, one sentence, no hashtag, no stage direction.
LINE = "I rang, you slapped me, apologized to the lamp, and went back to sleep."

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 100, f"entry must be 1-100 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
