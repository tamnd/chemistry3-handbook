"""The data set old-observations: six pieces of evidence and three schemes.

There is nothing to fetch. The pieces are told in our own words from the Nobel Lecture of H. A. Krebs (1953), see CITATION.md, and
this file holds them. It writes extract/pieces.csv and checks what the lab of Chapter 7 says about the crosses.

usage:
  python3 -I fetch.py --check       compare the file with the pieces below, and check the crosses
  python3 -I fetch.py --write       write the file
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "extract", "pieces.csv")
HEAD = ("piece", "from", "to", "who", "observation", "against_line", "against_branch", "against_circle")
PIECES = [
    ("A", 1937, 1937, "Martius and Knoop", "citrate turns into 2-oxoglutarate", 0, 0, 0),
    ("B", 1936, 1936, "Stare and Baumann", "a little of a four-carbon acid makes tissue take up several times the oxygen that burns the acid", 1, 0, 0),
    ("C", 1906, 1920, "Thunberg; Batelli and Stern", "of more than 60 substances a few burn fast, among them five acids", 0, 0, 0),
    ("D", 1937, 1937, "Krebs and Johnson", "tissue makes citrate when oxaloacetate is added", 0, 1, 0),
    ("E", 1937, 1937, "Krebs and Johnson", "a little citrate does the same as a little succinate", 1, 0, 0),
    ("F", 1936, 1936, "Stare and Baumann", "the four-carbon acid that was added is found again afterwards", 1, 0, 0),
]


def text():
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(PIECES)
    return out.getvalue()


def main(args):
    if args == ["--write"]:
        with open(PATH, "w", encoding="utf-8") as f:
            f.write(text())
    elif args != ["--check"]:
        print(__doc__)
        return 2
    with open(PATH, encoding="utf-8") as f:
        if f.read() != text():
            print("fault: pieces.csv is not what this program holds")
            return 1
    line, branch, circle = (sum(p[k] for p in PIECES) for k in (5, 6, 7))
    if (line, branch, circle) != (3, 1, 0):
        print("fault: the crosses are", line, branch, circle)
        return 1
    print("six pieces; three speak against the line, one against the branch, none against the circle: good")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
