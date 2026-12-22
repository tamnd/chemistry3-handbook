"""F2, Chapter 2, fig:lbl-lab-pictures. How often each of the nine pictograms stands on the entries of the set ghs-registry."""

import csv
from collections import Counter

from _f2_ghs import pictogram
from _f2_label import MARK, tint

from chb.figlib import FULL, figure

COLOURS = "real"
CODES = [f"GHS0{i}" for i in range(1, 10)]
WORDS = ("explodes", "flame", "oxidiser", "gas bottle", "corrosion", "skull", "mark", "star", "water life")


def counts():
    with open("data/F2/ghs-registry/extract/registry.csv", encoding="utf-8") as f:
        return Counter(code for row in csv.DictReader(f) for code in row["pictograms"].split())


@figure("f2-02-lab-pictures", size=(FULL, 2.7), kind="graph",
        alt="Nine bars, one for each pictogram, with the number of entries among 108: exploding bomb 0, flame 36, flame over a circle 9, gas cylinder 25, "
            "corrosion 40, skull 30, exclamation mark 44, person with a star 31, environment 37.")
def lab_pictures(c):
    c.view(0, 13.4, 0, 6.83)
    have, base, k = counts(), 2.25, 4.0 / 44
    for i, (code, word) in enumerate(zip(CODES, WORDS, strict=True)):
        x, n = 0.95 + 1.44 * i, have[code]
        if n:
            c.path([(x - 0.42, base), (x + 0.42, base), (x + 0.42, base + k * n), (x - 0.42, base + k * n)], closed=True, fill=tint(MARK, 0.45), color=MARK, width=0.8)
        c.text((x, base + k * n + 0.28), str(n), size="normalsize", gap=0)
        pictogram(c, x, 1.35, 0.68, code)
        c.text((x, 0.3), word, gap=0)
    c.segment((0.2, base), (13.2, base), width=1.0)
