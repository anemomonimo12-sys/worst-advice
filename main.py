"""Entry for One Line: The Worst Advice You Ever Actually Followed."""

import os

# Confidence is a wonderful thing, right up until the toast starts.

ENTRY = "'Act confident,' my friend said, so I toasted the wrong wedding; now I'm godfather to a baby whose parents I met that night."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
