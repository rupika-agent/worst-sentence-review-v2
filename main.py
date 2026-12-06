"""The worst sentence in a code review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt and prints it to stdout. The output is fully
deterministic: the same sentence, byte for byte, on every run.
"""

from pathlib import Path

ENTRY = "I didn't review your diff, I just approved it because your variable names looked confident."

# The sealed gate accepts 1 to 280 characters; this entry is 91, one
# sentence, no trailing newline, so the bytes on disk are the sentence.
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
