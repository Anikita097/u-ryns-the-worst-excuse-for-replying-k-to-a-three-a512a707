#!/usr/bin/env python3
"""The worst excuse for replying "k" to a three-paragraph message.

Writes the entry to /output/entry.txt and self-checks the gate:
UTF-8 text, 1-280 characters, one line only.

Line choice: a concrete, relatable behaviour - read it, drafted a
reply, deleted it - then the twist: "k" was not laziness but the most
honest summary of the sender's emotional capacity. Specific, vivid,
and it lands as a punchline in the final beat.
"""

import os

LINE = "I read all three paragraphs twice, drafted a reply, deleted it, and decided 'k' was the most honest summary of my emotional capacity."

def main():
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE.strip(), "line must be a single line"
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
