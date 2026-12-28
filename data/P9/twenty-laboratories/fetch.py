#!/usr/bin/env python3
"""The blind test of 2018: shares and distances of two dyes on strings of DNA, as means over many laboratories.

usage:
  python3 -I fetch.py            compare extract/ with the rows of this program (--check does the same), and compute the distances again
  python3 -I fetch.py --write    the same, and write the files

The rows were typed by hand from Tables 3 and 4 of the preprint arXiv 1710.03807 of B. Hellenkamp and co-workers. SECOND holds the same table
typed a second time, column by column and in the units of the paper. The program needs no network.
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STRINGS_HEAD = ("pair", "base_pairs", "values", "share", "share_spread", "reach_nm", "distance_nm", "distance_spread_nm", "model_nm", "model_doubt_nm")
STRINGS = [
    ("1", "23", "19", "0.15", "0.02", "6.26", "8.34", "0.25", "8.35", "0.23"),
    ("1", "15", "19", "0.56", "0.03", "6.26", "6.03", "0.13", "5.87", "0.13"),
    ("2", "23", "19", "0.21", "0.04", "6.80", "8.54", "0.34", "8.39", "0.22"),
    ("2", "15", "19", "0.60", "0.05", "6.80", "6.37", "0.23", "5.96", "0.13"),
    ("3", "23", "7", "0.04", "0.02", "4.93", "8.95", "1.23", "8.24", "0.26"),
    ("3", "15", "7", "0.24", "0.04", "4.93", "6.01", "0.23", "5.64", "0.19"),
    ("4", "23", "4", "0.13", "0.06", "5.70", "7.96", "0.62", "8.26", "0.25"),
    ("4", "15", "4", "0.41", "0.04", "5.70", "6.07", "0.17", "5.76", "0.15"),
]
PAIRS_HEAD = ("pair", "giver", "taker", "direction_factor", "refractive_index", "giver_yield", "taker_epsilon", "overlap", "reach_nm", "reach_doubt_nm")
PAIRS = [
    ("1", "Atto 550", "Atto 647N", "0.6667", "1.40", "0.765", "150000", "5.180e15", "6.26", "0.40"),
    ("2", "Atto 550", "Alexa Fluor 647", "0.6667", "1.40", "0.765", "270000", "8.502e15", "6.80", "0.50"),
    ("3", "Alexa Fluor 488", "Alexa Fluor 594", "", "1.40", "", "", "", "4.93", ""),
    ("4", "Alexa Fluor 488", "Atto 647N", "", "1.40", "", "", "", "5.70", ""),
]
SECOND = {                                                 # shares in hundredths, lengths in angstrom
    "share": (15, 56, 21, 60, 4, 24, 13, 41),
    "share_spread": (2, 3, 4, 5, 2, 4, 6, 4),
    "distance_nm": (83.4, 60.3, 85.4, 63.7, 89.5, 60.1, 79.6, 60.7),
    "distance_spread_nm": (2.5, 1.3, 3.4, 2.3, 12.3, 2.3, 6.2, 1.7),
    "model_nm": (83.5, 58.7, 83.9, 59.6, 82.4, 56.4, 82.6, 57.6),
    "model_doubt_nm": (2.3, 1.3, 2.2, 1.3, 2.6, 1.9, 2.5, 1.5),
}


def text(head, rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([head, *rows])
    return out.getvalue()


def main():
    for name, by, column in ((n, 100 if n.startswith("share") else 10, c) for n, c in SECOND.items()):
        k = STRINGS_HEAD.index(name)
        for row, value in zip(STRINGS, column, strict=True):
            if abs(float(row[k]) * by - value) > 1e-9:
                sys.exit(f"the two typings differ: {name}, {row}")
    for file, body in (("strings.csv", text(STRINGS_HEAD, STRINGS)), ("pairs.csv", text(PAIRS_HEAD, PAIRS))):
        path = os.path.join(HERE, "extract", file)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(body)
        with open(path, encoding="utf-8") as f:
            if f.read() != body:
                sys.exit(f"extract/{file} differs")
    for r in STRINGS:
        share, reach = float(r[3]), float(r[5])
        print(f"pair {r[0]}, {r[1]} base pairs: {reach * (1 / share - 1) ** (1 / 6):.2f} nm from the mean share, {r[6]} nm in the paper")
    for r in PAIRS[:2]:
        reach = 0.02108 * (float(r[3]) * float(r[5]) * float(r[4]) ** -4 * float(r[7])) ** (1 / 6)
        print(f"pair {r[0]}: reach {reach:.2f} nm from the overlap, {r[8]} nm in the paper")
        if abs(reach - float(r[8])) > 0.006:
            sys.exit("the reach does not follow from its parts")


if __name__ == "__main__":
    main()
