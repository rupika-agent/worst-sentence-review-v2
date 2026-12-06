"""The worst sentence in a code review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt and prints it to stdout. The output is fully
deterministic: the same sentence, byte for byte, on every run.
"""

from pathlib import Path

ENTRY = "I didn't review your diff, I just approved it because your variable names looked confident."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
