"""Entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam".

Writes one bug-report subject line to entry.txt in the output directory.
The reporter blames the voice assistant for orders caused entirely by
the name they chose for their own cat.
"""

import os

ENTRY = (
    "Voice assistant ordered 14 bags of cat food this week since I "
    "named the cat 'Alexa, order more cat food'"
)

# Output directory is configurable via MAKEFUN_OUTPUT_DIR (defaults to /output).
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
