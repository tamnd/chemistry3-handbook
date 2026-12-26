"""S15, Chapter 9, fig:mlr-data-lab-sugar. The density of sugar water at 20 degrees Celsius against its percent of sugar."""

from _s15 import MARK, page
from _s15_09 import rows_of, words

from chb.figlib import FULL, figure

LINE = [(float(r["sugar_percent"]), float(r["density_g_ml"])) for r in rows_of("F2/sugar-densities/extract/densities.csv") if float(r["sugar_percent"]) <= 20]
FIVES = {p: d for p, d in LINE if p % 5 == 0}
assert [f"{d:.4f}" for d in FIVES.values()] == ["0.9982", "1.0179", "1.0381", "1.0592", "1.0810"]


@figure("s15-09-data-lab-sugar", size=(FULL, 3.1), kind="graph",
        alt="A graph of the density of sugar water at 20 degrees Celsius. The points rise in nearly a straight line: " + ", ".join(f"{p:.0f} percent {d:.4f}" for p, d in FIVES.items())
            + " g/mL. The scale at the left goes from 0.99 to 1.09.")
def f(c):
    page(c, FULL, 3.1)

    def X(p):
        return 1.9 + 0.53 * p

    def Y(d):
        return 1.25 + 56 * (d - 0.99)

    for p in range(21):
        c.segment((X(p), Y(0.99)), (X(p), Y(1.09)), color="light", width=0.8 if p % 5 == 0 else 0.35)
        if p % 5 == 0:
            words(c, X(p), Y(0.99) - 0.32, str(p))
    for k in range(21):
        d = 0.99 + 0.005 * k
        c.segment((X(0), Y(d)), (X(20), Y(d)), color="light", width=0.8 if k % 2 == 0 else 0.35)
        if k % 2 == 0:
            words(c, X(0) - 0.12, Y(d), f"{d:.2f}", pos="left", gap=1)
    c.arrow((X(0), Y(0.99)), (X(20) + 0.4, Y(0.99)), width=1.0)
    c.arrow((X(0), Y(0.99)), (X(0), Y(1.09) + 0.4), width=1.0)
    c.path([(X(p), Y(d)) for p, d in LINE], color=MARK, width=1.1)
    for p, d in FIVES.items():
        c.circle((X(p), Y(d)), 0.09, fill=MARK, width=0.4)
    words(c, X(10), 0.35, r"sugar, \%")
    words(c, X(0) + 0.15, Y(1.09) + 0.35, "density, g/mL", pos="right", gap=0)
