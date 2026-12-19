"""Late-to-work excuse entry, first draft after team review.

A tiny domestic negotiation instead of traffic or oversleeping: the
key protesting inside the lock is specific, visual, and one line.
"""

import os

LINE = (
    "Sorry I'm late - my house key staged a tiny protest inside the "
    "lock, and negotiations took longer than my commute."
)


def main() -> None:
    # Revised guard: one line inside the 160-character gate.
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
