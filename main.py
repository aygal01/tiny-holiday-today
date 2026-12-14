"""Name a Tiny Holiday for Today.

Writes one invented tiny holiday (name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt,
and also prints it.
"""

import os

HOLIDAY = (
    "Second-Chair Day: pull up an empty chair for someone you miss, "
    "set out their favorite snack, and tell it one good story from today."
)


def main() -> None:
    text = HOLIDAY.strip()
    assert 1 <= len(text) <= 140, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
