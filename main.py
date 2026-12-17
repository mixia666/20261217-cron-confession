"""Cron Job Confessions: one excuse, at most 140 characters.

The joke is built from the blunder itself: 'monthly' misread as
'minutely', the lonely cron asterisks, and a monthly report that
arrived as a 1,440-part serial whose penultimate part is the apology.
128 characters, inside the 140-character gate with room to spare.
"""

import os

LINE = (
    "My cron read 'monthly' as 'minutely' — the asterisks looked lonely. "
    "Your report now has 1,440 parts; part 1,439 is this apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
