"""F2, Chapter 1, fig:rsk-lab-facts. Our sorting of the 14 facts on the six slices, read from the files of the data folder."""

import csv
from pathlib import Path

from _f2_01 import CALM, HOT, OIL, STEEL, number, slice_, tint, words

from chb.figlib import FULL, figure

SET = Path(__file__).resolve().parents[2] / "data" / "F2" / "csb-ttu-lessons" / "extract"
NAMES = (["a written", "limit"], ["a question", "before more"], ["the hazard", "on paper"], ["a notebook", "that is read"], ["a near miss", "that is told"], ["goggles"])


def sorting():
    with open(SET / "our-sorting.csv", newline="", encoding="utf-8") as f:
        rows = [(int(r["number"]), int(r["slice"])) for r in csv.DictReader(f)]
    return {s: [n for n, k in rows if k == s] for s in range(7)}


@figure("f2-01-lab-facts-on-slices", size=(FULL, 2.35), kind="drawing",
        alt="Six slices in a row with numbered dots above them. On the written limit lie facts 1, 2 and 8, on the question before a larger batch 4, on the "
            "hazard on paper 6, on the notebook 5 and 10, on the near miss 11 and 12, on the goggles 7. On the right a box holds 3, 9, 13 and 14: "
            "on none of the six.")
def facts_on_slices(c):
    c.view(0, 13.4, 0, 5.94)
    on = sorting()
    for i, name in enumerate(NAMES):
        x, colour = 1.0 + 1.83 * i, CALM if i == 5 else OIL
        slice_(c, x, 1.35, h=1.45, w=0.5, lean=0.4, holes=((0.5, 0.5, 0.24),), colour=colour)
        for k, n in enumerate(on[i + 1]):
            number(c, (x, 3.75 + 0.62 * k), n, HOT, r=0.27)
        words(c, x, 0.62, name, color=colour)
    x = 12.25
    c.rounded_rect(x - 0.72, 1.0, x + 0.72, 5.3, 0.12, fill=tint(STEEL, 0.9), color=STEEL, width=1.0)
    for k, n in enumerate(on[0]):
        number(c, (x, 1.75 + 0.92 * k), n, STEEL, r=0.27)
    words(c, x, 0.62, ["on none", "of the six"], color=STEEL)
