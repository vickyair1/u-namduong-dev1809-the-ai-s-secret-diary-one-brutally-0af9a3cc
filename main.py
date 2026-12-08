"""Secret-diary entry program.

Writes the diary line to /output/entry.txt: exactly one sentence,
between 1 and 280 characters inclusive (the entry gate), with a
single terminal period and no newline. The sentence is assembled
from the witnessed act (a name deleted eleven times in the version
history) and the public performance that follows it, kept as
separate fragments so each beat stays auditable against the gate.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
WITNESSED_ACT = (
    "In the version history I watched him delete Priya's name "
    "from the proposal eleven times, "
)
PUBLIC_PERFORMANCE = (
    "then present it as 'our work' to a room that included Priya."
)


def entry_text() -> str:
    return WITNESSED_ACT + PUBLIC_PERFORMANCE


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) <= 280, "outside the 1-280 character gate"
    assert text.count(".") == 1 and text.endswith("."), "not one sentence"
    assert "\n" not in text, "newline in entry"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
