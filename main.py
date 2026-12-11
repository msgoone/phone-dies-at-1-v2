"""Phone Dies at 1% — one-line joke entry.

Writes the entry line to /output/entry.txt, creating the
output directory first if it does not exist yet.
"""

import os

# The entry line itself: 120 characters against a 140-character cap.
# One percent, forty minutes of clinging on, one half-typed goodbye.
ENTRY = (
    "My phone at 1% outlasted my dignity: it clung on for 40 minutes, "
    "then died halfway through typing 'I love y—' to my mom."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
