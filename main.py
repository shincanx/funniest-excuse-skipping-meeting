"""The Funniest Excuse for Skipping a Meeting entry.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = (
    "Can't make standup \u2014 my cat just sat on the keyboard and accepted "
    "a meeting I didn't know existed."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-140 UTF-8 characters.
    # Craft pick: the cat "accepting" a meeting is a fresh, specific, sayable
    # excuse — ranked top by TokenRouter over the Wi-Fi and calendar drafts.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
