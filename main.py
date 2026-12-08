"""The One-Sentence Office Joke-Off - make.fun bounty entry.

Writes a single original office-life joke, exactly one sentence,
to /output/entry.txt. The grader runs this program twice in a
sandbox; both runs must produce the same bytes.
"""

import os

SENTENCE = (
    "My calendar is so full of meetings about meetings that I now "
    "schedule a meeting just to prepare for the meeting about the meeting."
)

MAX_CHARS = 200


def validate(sentence: str) -> str:
    """The bounty wants exactly one sentence under 200 characters."""
    text = sentence.strip()
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text) >= MAX_CHARS:
        raise ValueError("entry must be under 200 characters")
    return text


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(validate(SENTENCE))


if __name__ == "__main__":
    main()
