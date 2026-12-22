"""P2, Chapter 6, fig:fas-two-papers. The recipes of the two papers and of the home lab on one map: they overlap."""

import csv
import math
import os

from _p2_06 import IODINE, KERR, MARK, ROOT, nine

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

NEW = "#7B2D8B"
# alsaleh2025, sections 5.2 and 5.3, in mol/L: iodine atoms from .. to, peroxide from .. to. The peroxide of the last
# series comes from its ratio to the iodine, 0.88 to 4.9, because the printed 6.7e-2 does not fit that ratio.
SERIES = (((6.1e-3, 1.2e-2), (6.7e-3, 6.7e-3)), ((4.0e-3, 1.2e-2), (0.12, 0.12)), ((7e-3, 7e-3), (3.3e-2, 0.17)),
          ((7.5e-3, 7.5e-3), (0.88 * 7.5e-3, 3.6e-2)))
STRONG = 0.0912 * 145                                  # 15 mL of peroxide of 3 percent; the volume is 140 mL + Lugol
assert abs(15 * 30 / 34.0147 / 145 - 0.0912) < 1e-4


def log(x, y):
    return math.log10(1000 * x), math.log10(1000 * y)


@figure("p2-06-two-papers", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A map with two log axes: peroxide against iodide at the start. The recipes of 2019, where order 2 fits, "
            "lie in the same part of the map as one half of the recipes of 2025, where order 1 fits. The other half of "
            "2025 has as much peroxide as iodide. The home lab is just above the recipes of 2019.")
def two_papers(c):
    xt, yt = (3, 5, 10, 20), (3, 10, 30, 100, 300)
    pl.plot_frame(c, math.log10(2.5), math.log10(22), math.log10(3), math.log10(350), x="m_0", y="p_0",
                  xunit="mmol/L", yunit="mmol/L", xticks=[math.log10(v) for v in xt],
                  yticks=[math.log10(v) for v in yt], xticklabels=[str(v) for v in xt],
                  yticklabels=[str(v) for v in yt])
    c.curve([log(3e-3, 3e-3), log(2.2e-2, 2.2e-2)], color="muted", width=0.6, dash="dashed")
    c.text(log(1.35e-2, 1.35e-2), "as much peroxide as iodide", pos="below right", color="muted", gap=2)
    for m, p in SERIES:
        c.curve([log(m[0], p[0]), log(m[1], p[1])], color=NEW, width=3.0)
    lugol = [KERR["lugol_mL"][list(KERR["m0_mol_per_L"]).index(m)] for m in nine()[0]]
    c.points([log(m, STRONG / (140 + v)) for m, v in zip(nine()[0], lugol, strict=True)], color=IODINE, r=2.4)
    with open(os.path.join(ROOT, "sims", "P2", "vitamin-c-clock", "out", "readings-simulated.csv"),
              encoding="utf-8") as f:
        rows = {(float(r["m0_mM"]), float(r["p0_mM"])) for r in csv.DictReader(x for x in f if x[0] != "#")}
    for m, p in sorted(rows):
        c.point(log(m / 1000, p / 1000), color=MARK, r=2.4, hollow=True)
    c.text(log(1.42e-2, 0.0885), "2019: order 2", pos="right", color=IODINE, gap=2)
    c.text(log(1.0e-2, 2.3e-2), "2025: order 1", pos="center", color=NEW)
    c.text(log(8.4e-3, 0.2), "home lab: test it", pos="right", color=MARK, gap=3)
