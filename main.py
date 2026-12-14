"""Write one single-sentence excuse for being late to /output/entry.txt.

The joke: the classic "I put it in a safe place" turned into a
witness-protection gag, so the keys are not lost, they are being
protected from the speaker. One sentence, sayable to a boss, and it
skips the traffic / alarm / pet cliches entirely.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I put my keys in a safe place, "
    "and that place has since entered witness protection."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE
    assert EXCUSE.endswith(".")
    # Exactly one sentence-ending period, at the very end.
    assert EXCUSE.count(".") == 1
    assert "\n" not in EXCUSE

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")

    # Read back what the grader will see and verify it round-trips:
    # valid UTF-8, 1-160 characters, one line, exactly the excuse.
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read().decode("utf-8")
    assert written == EXCUSE + "\n", repr(written)
    assert 1 <= len(written.strip()) <= 160
    assert len(written.strip().splitlines()) == 1


if __name__ == "__main__":
    main()
