#!/usr/bin/env python3
"""Where a marked carbon monoxide ends when an acetyl complex of manganese loses one CO and becomes a methyl complex, for two stories.

usage:
  python3 -I fetch.py            count and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

The complex is an octahedron. The acetyl group stands above, four CO stand at the side, one below. One of the four at the side is lost, each with
the same chance. In the story "walk" the methyl group goes into the hole. In the story "push" the CO of the acetyl group goes there.
First way: the places have numbers 0 to 3 round a ring, and two places are opposite when the numbers differ by 2.
Second way: the places are vectors, and two groups are trans when the product of their vectors is -1.
The throws are chance numbers of a program with a fixed start, no measurement. The program needs no network and no other package.
"""

import csv
import io
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE = ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))
UP = (0, 0, 1)
CASES = {"one": (0,), "two neighbours": (0, 1), "two opposite": (0, 2)}


def by_number(marks, lost, story):
    left = [m for m in marks if m != lost]
    return sorted("trans" if story == "walk" and (m - lost) % 4 == 2 else "cis" for m in left)


def by_vector(marks, lost, story):
    methyl = SIDE[lost] if story == "walk" else UP
    return sorted("trans" if sum(a * b for a, b in zip(methyl, SIDE[m])) == -1 else "cis" for m in marks if m != lost)


def shares():
    rows = []
    for case, marks in CASES.items():
        for story in ("walk", "push"):
            out = {}
            for lost in range(4):
                a, b = by_number(marks, lost, story), by_vector(marks, lost, story)
                assert a == b, (case, story, lost)
                word = " and ".join(a) or "none"
                out[word] = out.get(word, 0) + Fraction(1, 4)
            assert sum(out.values()) == 1
            rows += [(case, story, word, str(v), f"{100 * float(v):g}") for word, v in sorted(out.items())]
    return rows


def throws():
    rows = []
    for story in ("walk", "push"):
        chance, got = random.Random(1967), {"none": 0, "cis": 0, "trans": 0}
        for n in range(1, 1001):                                         # one long row of throws, written down at three moments
            got["".join(by_number((0,), int(4 * chance.random()), story)) or "none"] += 1
            if n in (20, 100, 1000):
                rows.append((story, n, got["none"], got["cis"], got["trans"]))
    return rows


def table(head, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return out.getvalue()


def main():
    files = {"shares.csv": table(("marks_beside_the_acetyl_group", "story", "marks_seen_from_the_methyl_group", "share", "percent"), shares()),
             "throws.csv": table(("story", "throws", "none", "cis", "trans"), throws())}
    for name, text in files.items():
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                sys.exit(f"extract/{name} differs from the count")
        print(f"{name}: ok")


if __name__ == "__main__":
    main()
