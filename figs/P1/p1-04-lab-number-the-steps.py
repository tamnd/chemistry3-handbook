"""P1, Chapter 4, fig:nuc-lab-number-the-steps. The strong line of the second family for ten metals from neodymium to
iridium, with the places that have no point."""

import csv
from pathlib import Path

from _p1_04 import NEG, POS, root

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

TABLE = "data/P1/moseley-1914/extract/l-lines.csv"
WAVE = {int(r["N"]): float(r["alpha_1e-8cm"]) for r in csv.DictReader(Path(TABLE).read_text().splitlines())
        if "(" not in r["alpha_1e-8cm"]}
SIGN = {60: "Nd", 62: "Sm", 63: "Eu", 64: "Gd", 66: "66", 68: "Er", 73: "Ta", 74: "W", 76: "Os", 77: "Ir"}
HOLES = [z for z in range(60, 78) if z not in SIGN]
assert HOLES == [61, 65, 67, 69, 70, 71, 72, 75] and all(z in WAVE for z in SIGN)
ONE = (root(WAVE[73]) - root(WAVE[68])) / 5
assert f"{ONE:.2f}" == "0.22"


@figure("p1-04-lab-number-the-steps", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The root of the frequency over the places 60 to 77. Ten points climb along one line from 11.2 at neodymium to "
            "14.9 at iridium. The places 61, 65, 67, 69 to 72 and 75 have no point. At 61 and 75, and at 72, there is a "
            "coloured ring on the line: these three elements were unknown in 1914. The other five empty places have a small "
            "blue ring: these elements were known, but they are not in the table.")
def number_the_steps(c):
    pl.plot_frame(c, 59, 78, 10.8, 15.4, x="", y="", xticks=tuple(range(60, 78, 2)), yticks=(11, 12, 13, 14, 15))
    pts = [(z, root(WAVE[z])) for z in SIGN]
    c.path(pts, color="muted", width=0.7)
    for p in pts:
        c.point(p, color="ink", r=2.1)
        c.text(p, SIGN[p[0]], pos="above left", gap=3)
    for z in HOLES:
        a = max(p for p in pts if p[0] < z)
        b = min(p for p in pts if p[0] > z)
        y = a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0])
        new = z in (61, 72, 75)
        c.point((z, y), color=POS if new else NEG, r=3.0 if new else 2.2)
        c.point((z, y), color="white", r=1.9 if new else 1.3)
        if new:
            c.text((z, y), str(z), pos="below right", gap=3, color=POS)
    c.text((59.4, 15.0), "root of the frequency", pos="right", gap=0)
    c.text((68.5, 10.8), "place in the row", pos="below", gap=15)
