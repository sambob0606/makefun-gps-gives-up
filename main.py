"""Where the GPS Finally Gives Up: write one line the device says as it quits."""

import os

ENTRY = (
    "In 200 feet, continue without me. After your last three turns, "
    "I'd rather not be involved in where this goes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.strip()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
