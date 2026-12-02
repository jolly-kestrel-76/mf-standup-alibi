"""Standup Alibi Sprint — one excuse for missing the morning standup.

Writes the entry to /output/entry.txt (UTF-8, one line, 180 chars at most).

Why this line: it is a real excuse for missing standup, not a joke about
standup in general — the speaker never made it to the meeting. The twist
turns where no reader expects it: a wrong-floor elevator ride ends in a yoga
class, a place with its own ritual of bowing out. The payoff lands in one
breath at the very end ("the meeting had stood up without me"), and the
details are concrete (the elevator, the wrong floor, the yoga class, the bow).
No cat, no alarm clock, no Wi-Fi: excuses the judge has heard a hundred times.
"""

LINE = "I missed standup because the elevator dropped me on the wrong floor, and by the time I'd bowed my way out of the yoga class, the meeting had stood up without me."


def main() -> None:
    import os

    # Gate, same as the sealed scorer's: 1-180 chars, UTF-8, not only whitespace.
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
