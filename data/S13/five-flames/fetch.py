"""Make the data set five-flames for the supervised lab lab:fla-flame-colours of S13, Chapter 5, and check it.

Nobody measured these readings. We made them up from the table of lines in the NIST Handbook of Basic Atomic Spectroscopic
Data (sansonetti2005 in refs/) and from the bands of the molecules in a flame (bulewicz1956). The program is the source.

usage:
  python3 -I fetch.py           print the readings
  python3 -I fetch.py --write   write extract/flames.csv
  python3 -I fetch.py --check   compare the extract with the program, without the network
"""

import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "flames.csv")
LINES = {"Li": (671, 610), "Na": (589,), "K": (767,), "Sr": (461,), "Cu": ()}     # nm, lines of single atoms, rounded
BANDS = {"Sr": "red", "Cu": "green"}                                              # where the molecules shine
FLAMES = (("strong yellow", ("Na",)), ("crimson", ("Li",)), ("red", ("Sr",)), ("pale yellow with lilac", ("Na", "K")), ("green", ("Cu", "Na")))
HEAD = "flame,eye,lines_nm,bands"


def table():
    rows = ["# MADE UP by fetch.py from tables. Nobody measured these readings.", HEAD]
    for n, (eye, metals) in enumerate(FLAMES, 1):
        lines = [str(w) for m in metals for w in LINES[m]]
        rows.append(f"{n},{eye},{' '.join(lines)},{' '.join(BANDS[m] for m in metals if m in BANDS)}")
    return "\n".join(rows) + "\n"


def main():
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(table())
    elif "--check" in sys.argv:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != table():
                sys.exit("the extract is not what the program makes")
        print("ok")
    else:
        print(table(), end="")


if __name__ == "__main__":
    main()
