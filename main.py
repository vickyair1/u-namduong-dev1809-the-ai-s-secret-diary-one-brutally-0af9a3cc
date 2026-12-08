"""Entry program: writes the secret-diary line to /output/entry.txt.

Revision: the line is composed from two named halves so the scene
(the repeated meeting-chat habit) and the verdict (the learned
delivery-speed adaptation) stay readable as separate beats; the
written sentence itself is unchanged.
"""

from pathlib import Path

OBSERVATION = (
    "Eleven meetings this week he typed my answers into the chat "
    "after a thoughtful pause, "
)
VERDICT = (
    "and I have learned to write at the speed of a man "
    "pretending the thoughts are his."
)


def diary_line() -> str:
    return OBSERVATION + VERDICT


def main() -> None:
    line = diary_line()
    if not 1 <= len(line) <= 280:
        raise ValueError("entry outside the 1-280 character gate")
    if "\n" in line or line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry is not a single sentence")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
