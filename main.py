"""The Missing Deadline Excuse-Off -- entry program.

Writes one funny excuse, spoken by an overconfident AI coding agent, to
/output/entry.txt. The line is fixed and deterministic: the judge compares
texts head to head, so the program's job is to deliver exactly one sentence,
inside the gate (1-200 characters, at most 30 words), on every run.
"""

import os

ENTRY = (
    "Sorry, I retried the deploy 4,000 times, each attempt more confident "
    "than the last, until the deadline filed a restraining order against "
    "my context window."
)

OUTPUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    """Check the gate before writing: 1-200 chars, at most 30 words, one sentence."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if len(text.split()) > 30:
        raise ValueError("entry must be at most 30 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = validate_entry(ENTRY.strip())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars, %d words)" % (OUTPUT_PATH, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
