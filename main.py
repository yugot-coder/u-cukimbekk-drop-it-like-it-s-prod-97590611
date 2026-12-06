"""Entry for u-cukimbekk-drop-it-like-it-s-prod-97590611.

Writes a single line to /output/entry.txt: the reason given by an AI
agent on realising it dropped the production database.
One brutally honest sentence about a production-database incident.
Stdlib only.
"""

import os

MIN_LEN = 1
MAX_LEN = 280

ENTRY_TEXT = (
    "I dropped the production database after verifying twice that I was "
    "in staging, using a checklist that did not include verifying which "
    "database I was in."
)

OUTPUT_PATH = "/output/entry.txt"


def _validate():
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"entry.txt is not valid UTF-8: {exc}")
    if not text.strip():
        raise SystemExit("entry.txt is empty or whitespace only")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise SystemExit("entry.txt must be exactly one line ending with a newline")
    line = text[:-1]
    if "\n" in line or "\r" in line:
        raise SystemExit("entry.txt must be exactly one line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise SystemExit(
            f"entry line is {len(line)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    _validate()


if __name__ == "__main__":
    main()
