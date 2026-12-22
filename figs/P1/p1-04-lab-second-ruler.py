"""P1, Chapter 4, fig:nuc-lab-second-ruler. How much longer the L lines of Moseley (1914) are than the lines in the tables of
today (nistxray2026, the L3-M5 lines that were measured), in percent, for the eight elements that were compared."""

import csv
from pathlib import Path

from _p1_04 import NEG

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

LINES = "data/P1/moseley-1914/extract/l-lines.csv"
OLD = {int(r["N"]): float(r["alpha_1e-8cm"].strip("()")) for r in csv.DictReader(Path(LINES).read_text().splitlines()) if r["alpha_1e-8cm"]}
TODAY = {42: ("Mo", 5.40663), 44: ("Ru", 4.845823), 60: ("Nd", 2.370526), 62: ("Sm", 2.199873), 66: ("Dy", 1.908839),
         68: ("Er", 1.784481), 74: ("W", 1.4763112), 76: ("Os", 1.391231)}
LONG = {z: 100 * (OLD[z] / v - 1) for z, (_, v) in TODAY.items()}
print({z: round(v, 2) for z, v in LONG.items()})
MEAN = sum(LONG.values()) / len(LONG)
assert f"{min(LONG.values()):.1f}" == "0.3" and f"{max(LONG.values()):.1f}" == "0.7"


@figure("p1-04-lab-second-ruler", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="A graph of how many percent the wavelengths of Moseley are longer than those of today, over the place in the row. "
            "The eight metals are Mo, Ru, Nd, Sm, Dy, Er, W and Os. All eight dots lie above the zero line, between 0.3 "
            "and 0.7 percent.")
def second_ruler(c):
    pl.plot_frame(c, 38, 78, -0.3, 0.9, x=r"\text{place}", y=r"\text{too long by, percent}", xticks=(40, 45, 50, 55, 60, 65, 70, 75),
                  yticks=(-0.2, 0, 0.2, 0.4, 0.6, 0.8))
    c.segment((38, 0), (78, 0), color="ink", width=1.2)
    for z, v in LONG.items():
        c.segment((z, 0), (z, v), color=NEG, width=0.9)
        c.point((z, v), color=NEG, r=2.2)
        c.text((z, v), TODAY[z][0], pos="left" if z in (42, 66) else "above", gap=3)
    c.text((51.5, 0), "the ruler of today", pos="below", gap=4)
