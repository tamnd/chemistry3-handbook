"""Make the invented data set invented-glow-readings and check its numbers.

Nobody measured the readings. They come from one smooth curve that we chose, so this program is the source of the set. It uses no random numbers and no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/readings.csv
  python3 -I fetch.py --check   compare the extract with the program
"""

import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "readings.csv")
SOLUTIONS = (("standard", 0), ("standard", 5), ("standard", 10), ("standard", 20), ("standard", 40), ("standard", 80), ("standard", 160), ("standard", 320), ("tap water", 15.4))


def reading(sodium):
    """The invented reading for the sodium in mg/L."""
    return 3 + 12 * sodium / (1 + sodium / 60)


def text():
    """The whole file."""
    lines = ["# INVENTED readings, computed in fetch.py from a curve that we chose. Nobody measured them.", "solution,sodium_mg_per_l,reading"]
    lines += [f"{name},{sodium:g},{reading(sodium):.0f}" for name, sodium in SOLUTIONS]
    return "\n".join(lines) + "\n"


def main():
    """Print, write or check."""
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text())
    elif "--check" in sys.argv:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text():
                sys.exit("extract/readings.csv is not what the program makes")
        print("good: the extract is what the program makes")
    else:
        print(text(), end="")


if __name__ == "__main__":
    main()
