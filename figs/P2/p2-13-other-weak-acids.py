"""P2, Chapter 13, fig:sea-other-weak-acids. The answer goes wrong when the borate or the salt is forgotten."""

from _p2_13 import ACID, CARB, LAST, MARK, constants, find_ph, shares, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A, C, K = LAST[3] * 1e-6, LAST[2] * 1e-6, constants(*LAST[:2])
FRESH = (K[0], 10 ** -6.35, 10 ** -10.33, K[3], 1e-14, 0)
CASES = []
for k in (K, (*K[:5], 0), FRESH):
    p = find_ph(A, C, k)
    CASES.append((p, shares(p, k)[2] * C * 1e6))


@figure("p2-13-other-weak-acids", size=(FULL, 2.2), kind="graph", aspect="auto",
        alt="Two groups of three level bars. Computed with everything: pH 8.04 and carbonate 215. Without the borate: pH 8.20 and "
            "carbonate 300. With the constants of pure water and without borate: pH 9.52 and carbonate 270.")
def other_weak_acids(c):
    names = ("all of it", "borate forgotten", "constants of pure water")
    f = pl.Frame(c, (7.5, 9.6), (0, 3), box=(3.4, 0.6, 7.6, 3.4))
    f.axes("\\mathrm{pH}", "", xticks=(7.5, 8, 8.5, 9, 9.5), yticks=())
    g = pl.Frame(c, (0, 320), (0, 3), box=(8.9, 0.6, 12.6, 3.4))
    g.axes("[\\mathrm{CO_3^{2-}}]", "", xunit="µmol/kg", xticks=(0, 100, 200, 300), yticks=())
    for i, (words, (p, q)) in enumerate(zip(names, CASES)):
        y = 2.5 - i
        c.text((3.25, f(8, y)[1]), words, pos="left", gap=0)
        for h, v, lo, col, shown in ((f, p, 7.5, MARK, f"{p:.2f}"), (g, q, 0, CARB, f"{q:.0f}")):
            a, b = h(lo, y - 0.3), h(v, y + 0.3)
            c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color="ink" if not i else ACID, width=0.6, fill=tint(col, 0.5))
            c.text(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), shown, pos="center")
