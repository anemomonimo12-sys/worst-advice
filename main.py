"""One Line: The Worst Advice You Ever Actually Followed.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""

import os

ENTRY = (
    "'Always negotiate,' Dad said \u2014 I haggled at the funeral home "
    "and got banned from my uncle's service."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
