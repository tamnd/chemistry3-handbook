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
B0 = GLASS["b0_mM"]                                    # the iodine molecules of the tincture, before the clock starts
P1 = P0 - (C0 - B0)                                    # the peroxide makes the rest of the iodine
assert round(P0) == 176 and round(P1) == 171 and round(C0, 1) == 6.8 and round(100 * (P0 - P1) / P0) == 3
assert round(B0, 1) == 1.6 and round(P0 - P1, 1) == 5.2


@figure("p2-06-peroxide-hides", size=(WIDE, 2.1), kind="graph",
        alt="Four bars on one scale for one glass of the home lab. Peroxide: 176 mmol/L before the wait and 171 after "
            "it, 5.2 less or 3 percent. Vitamin C: 6.8 mmol/L before and nothing after; 1.6 of it went to the "
            "iodine of the tincture and 5.2 to the iodine that the peroxide made.")
def peroxide_hides(c):
    unit = 0.062                                       # length of 1 mmol/L
    for y, name, colour, before, after, words in (
            (4.2, "peroxide", PEROXIDE, P0, P1, ("5.2 less: 3 percent",)), (0, "vitamin C", VITC, C0, 0,
                                                                       ("1.6 to the iodine of the tincture,",
                                                                        "5.2 to the iodine from the peroxide"))):
        c.text((-2.6, y + 1.55), name, pos="left", color=colour, gap=0)
        for dy, value, when, k in ((1.7, before, "before", 0), (0.2, after, "after", 0.55)):
            c.path([(0, y + dy), (value * unit, y + dy), (value * unit, y + dy + 1.2), (0, y + dy + 1.2)],
                   color=colour if value else None, fill=tint(colour, k) if k else colour, closed=True, width=0.8)
            c.text((-0.1, y + dy + 0.6), when, pos="left", color="muted", tick=True)
            c.label((value * unit, y + dy + 0.6), f"{value:.{0 if value > 10 or not value else 1}f}", pos="right")
        for i, line in enumerate(words):
            c.text((after * unit + 2.0, y + 1.55 + 0.55 * (len(words) - 1) - 1.1 * i), line, pos="right", color=MARK)
    c.path([(0, 0), (0, 7.3)], width=0.6)
    c.text((0, -0.6), "amounts in mmol/L, by calculation", pos="right", color="muted", gap=0)
