"""F2, Chapter 14, fig:emg-lab-two-lists. The incidents in schools in two parts of the list, one square each."""

import csv
import pathlib

from _f2_14 import BAD, GOOD, tint, words

from chb.figlib import FULL, figure

HERE = pathlib.Path(__file__).resolve().parents[2]
ROWS = [(int(r["year"]), int(r["dead"]), int(r["injured"])) for r in csv.DictReader((HERE / "data/F2/csb-lab-incidents/extract/incidents.csv").open(encoding="utf-8")) if r["kind"] == "school"]
PARTS = []
for first, last in ((2006, 2008), (2011, 2018)):
    part = [r for r in ROWS if first <= r[0] <= last]
    PARTS.append((first, last, len(part), sum(r[1] + r[2] == 0 for r in part), sum(r[2] for r in part)))
assert PARTS == [(2006, 2008, 27, 13, 47), (2011, 2018, 35, 1, 126)]


@figure("f2-14-lab-two-lists", size=(FULL, 1.85), kind="graph",
        alt="Two groups of squares, one square for each incident in a school. 2006 to 2008: 27 squares, 13 of them dark, nobody hurt; 14 light ones with 47 injured. 2011 to 2018: 35 squares, only 1 of them dark; 34 light ones with 126 injured.")
def two(c):
    c.view(0, 13.4, 0, 4.68)
    s, g = 0.5, 0.1
    for x0, (first, last, n, free, hurt) in zip((0.2, 7.0), PARTS, strict=True):
        words(c, x0, 4.35, r"\textbf{" + f"{first} to {last}" + "}: " + f"{n} incidents", pos="right")
        for i in range(n):
            col, row = i % 9, i // 9
            x, y = x0 + col * (s + g), 3.45 - row * (s + g)
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=GOOD if i < free else tint(BAD, 0.6), color=None)
        words(c, x0, 1.05, f"nobody hurt: {free}", pos="right", color=GOOD)
        words(c, x0, 0.55, f"somebody hurt: {n - free}, with {hurt} injured people", pos="right", color=BAD)
