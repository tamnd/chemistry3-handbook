"""F3, Chapter 6, fig:prp-data-three-molecules. The uncertainty of three molecular weights in percent, on an axis of powers of ten."""

from math import log10

from _f3_06 import MEAN, READ
from _f3_06_lab import CO2, H2O, PBO

from chb.figlib import FULL, figure

P = {r"H\textsubscript{2}O": H2O, r"CO\textsubscript{2}": CO2, "PbO": PBO}
assert [f"{100 * m[1] / m[0]:.2g}" for m in P.values()] == ["0.0015", "0.0016", "0.23"]


@figure("f3-06-data-three-molecules", size=(FULL * 0.9, 1.7), kind="graph",
        alt="An axis in percent from 0.001 to 1, each mark ten times the one before. Water stands at 0.0015, carbon dioxide at 0.0016 and lead oxide at 0.23.")
def data_three_molecules(c):
    def x(p):
        return 3.4 * (log10(p) + 3)
    c.arrow((-0.2, 0), (x(1) + 0.6, 0), width=0.9)
    for p, t in ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1")):
        c.segment((x(p), 0), (x(p), 0.14), width=0.8)
        c.text((x(p), -0.35), t)
    c.text((x(0.0316), -0.95), "uncertainty, in percent of the weight")
    for i, (name, m) in enumerate(P.items()):
        p, y = 100 * m[1] / m[0], 0.55 + 0.6 * i
        c.segment((0, y), (x(p), y), color="muted", width=0.7, dash="dashed")
        c.point((x(p), y), r=3.2, color=MEAN if name == "PbO" else READ)
        c.text((-0.3, y), name, pos="left", gap=0)
        c.text((x(p) + 0.25, y), rf"{p:.2g}\%", pos="right", gap=0, color=MEAN if name == "PbO" else READ)
