"""Write the meeting excuse to /output/entry.txt.

One sentence, sixteen words: the shower rehearsal that fooled the brain
into marking the meeting attended.
"""

from pathlib import Path

LINE = (
    "Sorry, I rehearsed my update in the shower, "
    "and my brain marked the meeting as attended."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
