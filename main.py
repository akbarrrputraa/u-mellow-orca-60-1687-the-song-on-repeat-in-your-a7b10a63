"""Write the one-line entry for the make.fun song-on-repeat bounty."""

import os

ENTRY = (
    "'Holocene' by Bon Iver — three winters looping it in my headphones "
    "on night buses, thumb on replay before the last guitar faded for "
    "'I was not magnificent.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
