"""S13, Chapter 7, fig:roo-lab-prices-and-subshells. The first prices up to krypton, with the subshell that gets the new electron."""

import csv
from pathlib import Path

from _s13 import page
from _s13_07 import SUB

from chb.figlib import FULL, elements, figure, tint
from chb.figlib import physics as ph

TABLE = Path(__file__).resolve().parents[2] / "data/P1/moore-1958/extract/table-34.csv"
SPANS = (("1s", 1, 2), ("2s", 3, 4), ("2p", 5, 10), ("3s", 11, 12), ("3p", 13, 18), ("4s", 19, 20), ("3d", 21, 30), ("4p", 31, 36))
with open(TABLE, encoding="utf-8") as _f:
    FIRST = {int(r["Z"]): float(r["I"]) for r in csv.DictReader(_f) if r["I"] and int(r["Z"]) <= 36}
# What the text of the lab says: the price falls at the first element of each new subshell except 3d, and at six other places.
FALLS = {z for z in range(2, 37) if FIRST[z] < FIRST[z - 1]}
STARTS = {a for _, a, _ in SPANS[1:]}
assert STARTS - FALLS == {21} and {elements.SYMBOLS[z - 1] for z in FALLS - STARTS} == {"O", "S", "V", "Co", "Ni", "Se"}


@figure("s13-07-lab-prices-and-subshells", size=(FULL, 2.75), kind="graph",
        alt="The first prices of the elements 1 to 36 as a line. Bands behind the line show which subshell gets the new electron: 1s, 2s, 2p, 3s, 3p, 4s, 3d, "
            "4p. The first element of each new subshell has a thick ring. At lithium, boron, sodium, aluminium, potassium and gallium the line falls. "
            "At scandium, where 3d starts, it climbs a little.")
def prices(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 37), (0, 27), box=(1.1, 1.0, 13.0, 6.2))
    for name, a, b in SPANS:
        (x0, y0), (x1, y1) = f(a - 0.5, 0), f(b + 0.5, 27)
        colour = SUB[name[1]]
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="white", width=1.0, fill=tint(colour, 0.86), layer=0)
        c.label(((x0 + x1) / 2, y1 - 0.28), rf"{name[0]}\mathrm{{{name[1]}}}", pos="center", color=colour)
    f.axes("", r"\text{First price}", "", "eV", xticks=(1, 5, 10, 15, 20, 25, 30, 35), yticks=range(0, 26, 5))
    zs = range(1, 37)
    f.curve((list(zs), [FIRST[z] for z in zs]), width=1.1)
    for z in zs:
        c.point(f(z, FIRST[z]), r=1.7, color="ink")
    for z in sorted(STARTS):
        climbs = z not in FALLS
        c.circle(f(z, FIRST[z]), 0.15, color="#BE123C" if climbs else "ink", width=1.8, layer=3)
        c.label(f(z, FIRST[z]), rf"\mathrm{{{elements.SYMBOLS[z - 1]}}}", pos="above" if climbs else "below", gap=6, size="footnotesize")
    c.text((7.0, 0.25), "Proton number", pos="center")
