"""Entry for: The Funniest 2030 Prediction in One Line.

Writes a single one-line prediction (<= 160 characters) to
/output/entry.txt as UTF-8, as required by the competition harness.
"""

import os

# The one-line entry. Kept as a named constant so the text is easy to
# review and the length check below guards the 160-character limit.
ENTRY = "In 2030, my fridge will have a better social life than me — it already talks to the grocery store behind my back."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, over the 160 limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
