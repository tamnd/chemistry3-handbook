"""F2, Chapter 2, fig:lbl-lab-words. The signal word against the number of pictograms, from the set ghs-registry."""

import csv
from collections import Counter

from _f2_label import left, tint

from chb.figlib import FULL, figure

DANGER, WARNING = "#B3261E", "#D9A400"
ROWS = ((1, "one picture"), (2, "two"), (3, "three"), (4, "four or five"))


def counts():
    with open("data/F2/ghs-registry/extract/registry.csv", encoding="utf-8") as f:
        return Counter((min(len(r["pictograms"].split()), 4), r["signal"]) for r in csv.DictReader(f) if r["entry"] != "none")


@figure("f2-02-lab-words", size=(FULL, 2.35), kind="graph",
        alt="Four rows of boxes, one box for each entry. One picture: 13 of 30 have Danger. Two pictures: 26 of 30. Three: 31 of 32. Four or five: 16 of 16. "
            "The other boxes have Warning.")
def lab_words(c):
    c.view(0, 13.4, 0, 5.94)
    have, s = counts(), 0.265
    for i, (n, word) in enumerate(ROWS):
        y = 4.55 - 1.05 * i
        d, w = have[n, "danger"], have[n, "warning"]
        left(c, 0.05, y, word, size="normalsize")
        for j in range(d + w):
            x = 2.75 + s * j
            c.rounded_rect(x, y - 0.3, x + s - 0.05, y + 0.3, 0.03, fill=tint(DANGER, 0.25) if j < d else tint(WARNING, 0.55), color=DANGER if j < d else "#8A6A00", width=0.6)
        left(c, 11.5, y, f"{d} of {d + w}", size="normalsize")
    for x, colour, edge, k, word in ((2.75, DANGER, DANGER, 0.25, "Danger"), (5.2, WARNING, "#8A6A00", 0.55, "Warning")):
        c.rounded_rect(x, 5.35, x + 0.3, 5.85, 0.03, fill=tint(colour, k), color=edge, width=0.6)
        left(c, x + 0.45, 5.6, word, size="normalsize")
    left(c, 11.5, 5.6, "Danger", size="normalsize")
    c.text((6.7, 0.35), "one box is one substance of the common list", gap=0)
