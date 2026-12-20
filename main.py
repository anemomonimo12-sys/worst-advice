"""One Line: The Worst Advice You Ever Actually Followed.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""

import os

ENTRY = (
    "'Act confident,' my friend said, so I walked into the wrong wedding, gave a toast, and the bride's dad still texts me on Father's Day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
