"""A1, Chapter 5, fig:abt-real. The tables of Bower and Bates (1955) as titration curves, with the computed curves."""

import csv
from pathlib import Path

from _a1_05 import ANALYTE, BORIC, INDICATOR, PHOSPHORIC, PRODUCT, STRUT, dot, draw, graph, mean_charge, page, surplus
from _a1_numbers import PKA

from chb.figlib import FULL, figure

ROWS = [r for r in csv.DictReader(Path("data/A1/clark-lubs-1955/extract/buffers.csv").open())]
SALTS = (("3", PKA["phthalic acid"], 1, ANALYTE, "phthalate", (6, 3.55)), ("4", PHOSPHORIC, 1, PRODUCT, "phosphate", (6, 6.95)), ("5", BORIC, 0, INDICATOR, "boric acid", (6, 9.2)))


def made(pH, constants, sodium):
    """The mL of base for a pH in a flask that always has 100 mL, for 0.050 mol/L of the salt."""
    return 1000 * ((mean_charge(constants, pH) - sodium) * 0.05 - surplus(pH))


assert f"{made(4.5, PKA['phthalic acid'], 1):.1f}" == "4.1" and f"{made(5.5, PKA['phthalic acid'], 1):.1f}" == "27.5"
assert len([r for r in ROWS if r["table"] == "3"]) == 19


@figure("a1-05-real-curve-1955", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three computed curves between 0 and 50 mL of base, for phthalate from pH 4 to 7, for phosphate from pH 5 to 9 and for boric acid from pH 7 to 11, with measured dots. The dots of phthalate and phosphate lie a little under "
            "their lines, the dots of boric acid nearly on it.")
def real(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 55), (3, 12), (1.2, 1.15, 13.0, 6.85), range(0, 51, 10), range(3, 13), x="volume of base in mL, in a flask with 100 mL")
    for table, constants, sodium, colour, name, at in SALTS:
        pts = [(made(p, constants, sodium), p) for p in (3 + 9 * i / 900 for i in range(901))]
        draw(c, f, [q for q in pts if 0 <= q[0] <= 55], colour, 1.6)
        for r in ROWS:
            if r["table"] == table:
                dot(c, f(float(r["x_mL"]), float(r["pH"])), colour, 0.095)
        c.text(f(*at), STRUT + name, color=colour)
