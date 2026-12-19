"""Cat's Out-of-Office entry.

Writes the cat's one-line out-of-office auto-reply to /output/entry.txt.
"""

import os


def build_line() -> str:
    parts = [
        "Out of office: my human is on vacation, ",
        "so all urgent matters will be handled ",
        "by napping on your keyboard until further notice.",
    ]
    return "".join(parts)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = line.lower()
    for required in ("out of office", "human", "vacation", "napping", "keyboard"):
        if required not in lowered:
            raise ValueError(f"entry must mention {required!r}")


def main() -> None:
    line = build_line()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
