"""One Line: The Worst Advice You Ever Actually Followed.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""

import os

ENTRY = (
    "'Act confident,' my friend said, so I toasted the wrong wedding; now I'm godfather to a baby whose parents I met that night."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
