#!/usr/bin/env python3
"""Entry for make.fun: The One-Sentence Office Joke-Off.

Writes one original office-life joke - exactly one sentence, under
200 characters - to /output/entry.txt. Standard library only, no network,
deterministic: the same joke every run.

Before writing, the program checks the competition's own gate: the text
must be UTF-8, 1 to 199 characters, not only white space, and a single
sentence (one terminal period). If the joke ever failed the gate, the
program would refuse to write it instead of submitting an invalid entry.
"""

JOKE = (
    "The Wi-Fi went down during my performance review, and for the "
    "first time ever, my manager and I agreed on something: neither "
    "of us was connected."
)

MAX_CHARS = 199


def check_gate(text):
    """Return an error message if the text fails the competition gate."""
    if not text or not text.strip():
        return "empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return f"{len(text)} characters, over the {MAX_CHARS} limit"
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        return "not exactly one sentence"
    return None


def main():
    import os
    error = check_gate(JOKE)
    if error:
        raise SystemExit(f"gate failed: {error}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(f"gate passed: {len(JOKE)} characters, one sentence")
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
