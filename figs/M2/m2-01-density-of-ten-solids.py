"""M2, Chapter 1, fig:cub-ten. The density from the cell divided by the measured one, for the ten solids of the data lab."""

from _m2_01 import CELL, FULL, GREY, ONE, THREE, W, WRONG, cells, page, tint, words
from chb.figlib import figure

SHOW = {"9003308": "NaCl", "9004141": r"TiO$_2$", "9007457": "NaF", "9007497": r"Cu$_2$O", "9008597": "AgCl", "9008459": "Ag", "9008463": "Au",
        "5000115": r"FeS$_2$", "9000926": r"Fe$_3$O$_4$", "9008694": "PbS"}
MEASURED = cells("measured")
RATIO = {k: float(CELL[k]["density"]) / float(MEASURED[k]["density"]) for k in SHOW}
assert {k for k, v in MEASURED.items() if v["lab"] == "yes"} == set(SHOW)
assert [k for k, v in RATIO.items() if abs(v - 1) > 0.0055] == ["9008597"] and round(RATIO["9008597"], 3) == 1.047


@figure("m2-01-density-of-ten-solids", size=(FULL, 2.55), kind="graph",
        alt="A chart with ten rows, one for each solid, and the ratio from 0.98 to 1.06 along the bottom. Nine marks lie in a band from 0.99 to 1.01. The mark of silver chloride lies far to the right at 1.047.")
def f(c):
    page(c, FULL, 2.55)
    x0, x1, base, d = 1.9, W - 0.4, 1.25, 0.49
    top = base + d * 10

    def at(v):
        return x0 + (v - 0.98) / 0.08 * (x1 - x0)

    c.polygon([(at(0.99), base), (at(1.01), base), (at(1.01), top), (at(0.99), top)], fill=tint(THREE, 0.85), color="none")
    for k in range(9):
        v = 0.98 + 0.01 * k
        c.segment((at(v), base), (at(v), top), color="muted" if k != 2 else "ink", width=0.3 if k != 2 else 1.1)
        words(c, at(v), base - 0.28, f"{v:.2f}")
    c.segment((x0, base), (x1, base), color="ink", width=0.8)
    words(c, (x0 + x1) / 2, 0.38, "density from the cell, divided by the measured density")
    for i, (k, name) in enumerate(SHOW.items()):
        y = top - d * (i + 0.5)
        v, bad = RATIO[k], k == "9008597"
        words(c, x0 - 0.25, y, name, pos="left")
        c.segment((at(1), y), (at(v), y), color=WRONG if bad else ONE, width=1.2)
        c.circle((at(v), y), 0.11, fill=WRONG if bad else ONE, color="white", width=0.4)
        if bad:
            words(c, at(v) + 0.25, y, f"{v:.3f}", WRONG, pos="right")
    words(c, at(1.0125), top - 0.24, r"1 percent up or down", GREY, pos="right")
