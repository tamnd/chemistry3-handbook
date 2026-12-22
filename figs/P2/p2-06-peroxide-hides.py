"""P2, Chapter 6, fig:fas-peroxide-hides. The wait uses all the vitamin C and only a small part of the peroxide."""

import csv
import os

from _p2_06 import MARK, ROOT, VITC

from chb.figlib import WIDE, figure, tint

PEROXIDE = "#2F6DB5"
with open(os.path.join(ROOT, "sims", "P2", "vitamin-c-clock", "out", "readings-simulated.csv"), encoding="utf-8") as f:
    ROWS = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(line for line in f if line[0] != "#")]
GLASS = max(ROWS, key=lambda r: r["c0_mM"])            # the glass of the home lab with the most vitamin C
P0, C0 = GLASS["p0_mM"], GLASS["c0_mM"]
P1 = P0 - (C0 - GLASS["b0_mM"])                        # the peroxide makes the iodine that is not there at the start
assert round(P0) == 176 and round(P1) == 171 and round(C0, 1) == 6.8 and round(100 * (P0 - P1) / P0) == 3


@figure("p2-06-peroxide-hides", size=(WIDE, 2.1),
        alt="Four bars on one scale for one glass of the home lab. Peroxide: 176 mmol/L before the wait and 171 after "
            "it, 3 percent less. Vitamin C: 6.8 mmol/L before and nothing after.")
def peroxide_hides(c):
    unit = 0.062                                       # length of 1 mmol/L
    for y, name, colour, before, after, words in (
            (4.2, "peroxide", PEROXIDE, P0, P1, "3 percent less"), (0, "vitamin C", VITC, C0, 0, "all gone")):
        c.text((-2.6, y + 1.55), name, pos="left", color=colour, gap=0)
        for dy, value, when, k in ((1.7, before, "before", 0), (0.2, after, "after", 0.55)):
            c.path([(0, y + dy), (value * unit, y + dy), (value * unit, y + dy + 1.2), (0, y + dy + 1.2)],
                   color=colour if value else None, fill=tint(colour, k) if k else colour, closed=True, width=0.8)
            c.text((-0.1, y + dy + 0.6), when, pos="left", color="muted", tick=True)
            c.label((value * unit, y + dy + 0.6), f"{value:.{0 if value > 10 or not value else 1}f}", pos="right")
        c.text((after * unit + 2.0, y + 0.8), words, pos="right", color=MARK)
    c.path([(0, 0), (0, 7.3)], width=0.6)
    c.text((0, -0.6), "amounts in mmol/L, by calculation", pos="right", color="muted", gap=0)
