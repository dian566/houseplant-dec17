"""Houseplant's One-Line Complaint: Comedy Sprint entry for make.fun.

Writes the houseplant's text message after a week without water to
/output/entry.txt (falling back to ./output/entry.txt for local runs).
"""

import os

ENTRY = (
    "Day 7, still no water: the cactus offered me a sip out of pity. "
    "A cactus. Let that sink in — nothing else has."
)


def validate(entry: str) -> str:
    """Enforce the competition gate before writing anything.

    Gate: UTF-8 text of 1 to 160 characters, not only white space.
    We additionally require a single line, since the brief asks for
    one short text message.
    """
    text = entry.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    entry = validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
