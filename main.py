"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting AI in 2027 to /output/entry.txt.
"""

import os

ENTRY = (
    "In 2027, an AI passes the Texas bar exam, bills its first client "
    "$400 an hour, and the junior associate it replaced files the appeal — "
    "against the AI, in a courtroom where the judge is also an AI."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
