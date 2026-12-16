"""Write the bed's one-line excuse to /output/entry.txt.

The line is fixed: the program writes the same text on every run.
"""

from pathlib import Path

# The bed's excuse, in the bed's own voice: the bed as loyal
# co-conspirator with a legal case. The 6:30 alarm negotiates, the bed
# counters with a warm blanket and the cold floor, and the sleeper signs
# by rolling over — so staying is not the bed trapping anyone, it is the
# bed honoring the sleeper's own signature. Chosen over 11 other
# candidates in a pairwise self-judge (see the build notes); the
# runner-up was the "load-bearing" line this file first carried.
LINE = (
    "At 6:30 your alarm offered snooze, I countered with a warm blanket "
    "and one look at the cold floor, and you signed by rolling over "
    "— I'm not trapping you, I'm honoring your signature."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
