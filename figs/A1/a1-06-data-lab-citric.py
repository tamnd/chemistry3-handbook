"""A1, Chapter 6, fig:act-lab-citric. The constants of citric acid from the collection of IUPAC, and the lines of the rule of Davies."""

from _a1_06 import CITRIC, ONE, PKA, STRUT, THREE, TWO, W, page, step

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CONSTANTS = [round(k, 2) for k in PKA["citric acid"]]  # as printed in the table of the text
SUMS = [[k - 2 * (n + 1) * step(i) for n, k in enumerate(CONSTANTS)] for i in (0.1, 1.0)]
assert [[f"{v:.2f}" for v in r] for r in SUMS] == [["2.92", "4.33", "5.76"], ["2.93", "4.35", "5.79"]]


@figure("a1-06-data-lab-citric", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The three constants of citric acid against the salt from 0 to 1.5 mol/L. The lines of the rule of Davies fall fast, get flat and rise again. The dots at 0.1 mol/L lie on the lines, the dots at "
            "1.0 mol/L lie below them, by 0.3, 0.2 and 0.45.")
def citric(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 1.5), (2, 7), box=(1.4, 1.15, W - 2.3, 6.4))
    f.axes("", "", xticks=(0, 0.1, 0.5, 1, 1.5), xticklabels=("0", "0.1", "0.5", "1.0", "1.5"), yticks=range(2, 8), grid=True)
    c.text((6.3, 0.3), STRUT + "salt in mol/L", color="mutedtext")
    c.text((1.4, 6.85), r"$\mathrm{p}K'$", pos="right", gap=0)
    xs = [1.5 * (k / 150) ** 2 for k in range(151)]
    for n, ink in enumerate((ONE, TWO, THREE)):
        k0 = CONSTANTS[n]
        c.path(f.pts(xs, [k0 - 2 * (n + 1) * step(x) if x else k0 for x in xs]), color=ink, width=1.5)
        c.text(f(1.5, k0 - 2 * (n + 1) * step(1.5)), STRUT + ("first", "second", "third")[n] + " proton", pos="right", color=ink)
        for i, ks in CITRIC.items():
            c.circle(f(i, ks[n]), 0.1, n=20, fill=ink, color="white", width=0.6)
        line, seen = k0 - 2 * (n + 1) * step(1.0), CITRIC[1.0][n]
        c.arrow(f(1.0, line) - (0, 0.05), f(1.0, seen) + (0, 0.13), color="ink", width=0.9)
        c.text(f(1.0, (line + seen) / 2), f"{line - seen:.2f}", pos="right", gap=4)
