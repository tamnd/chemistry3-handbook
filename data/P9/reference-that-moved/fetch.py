#!/usr/bin/env python3
"""The quantum yield of one chemical counter of photons (iron(II) from ferrioxalate), as published between 1956 and 2011.

usage:
  python3 -I fetch.py            compare extract/yields.csv with the rows of this program (--check does the same), and print the step
  python3 -I fetch.py --write    the same, and write the file

The rows were typed by hand from two sources: the paper of J. R. Bolton and co-workers of 2011, in the copy of the National Institute of
Standards and Technology, and the abstract of the paper of J. Lee and H. H. Seliger of 1964. The program needs no network.
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ("wavelength_nm", "yield_of_iron", "doubt", "who", "kind", "read_in")
PAPER, ABSTRACT = "10.1016/j.jphotochem.2011.05.017", "10.1063/1.1725147"
ROWS = [
    ("240", "1.45", "0.03", "Goldstein and Rabani before 2011", "measured", PAPER),
    ("240", "1.42", "0.01", "Bolton and co-workers 2011", "measured", PAPER),
    ("253.0", "1.38", "0.03", "Bolton and co-workers 2011", "measured", PAPER),
    ("253.7", "1.25", "", "Hatchard and Parker 1956", "measured", PAPER),
    ("253.7", "1.40", "0.03", "Goldstein and Rabani before 2011", "measured", PAPER),
    ("255.3", "1.40", "0.02", "Bolton and co-workers 2011", "measured", PAPER),
    ("253.7", "1.39", "0.02", "Bolton and co-workers 2011", "recommended", PAPER),
    ("365.6", "1.26", "0.03", "Lee and Seliger 1964", "measured", ABSTRACT),
]


def main():
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([HEAD, *ROWS])
    path = os.path.join(HERE, "extract", "yields.csv")
    if "--write" in sys.argv:
        with open(path, "w", encoding="utf-8") as f:
            f.write(out.getvalue())
    with open(path, encoding="utf-8") as f:
        if f.read() != out.getvalue():
            sys.exit("extract/yields.csv differs")
    print(f"yields.csv: ok, {len(ROWS)} rows; from 1.25 to 1.39 is a factor of {1.39 / 1.25:.3f}")


if __name__ == "__main__":
    main()
