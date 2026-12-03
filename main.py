import os
import sys

LINE = "You were never too busy to reply; you saw it, opened three other apps, and decided being a person could wait."


def validate(text):
    if not isinstance(text, str):
        raise TypeError("line must be a string")
    if not text.strip():
        raise ValueError("line must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1-200 characters")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("line must end with exactly one sentence-ending period")
    text.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    sys.exit(main())
