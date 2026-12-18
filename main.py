"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I panicked: you fenced with me, golfed with me, then wedged "
    "me in a door — so when it rained I claimed asylum in the café stand "
    "and let the coat rack adopt me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
