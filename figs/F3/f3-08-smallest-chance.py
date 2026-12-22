"""F3, Chapter 8, fig:two-smallest-chance. The smallest chance by counting, for groups of two to six readings."""

from math import comb

from _f3_08 import GAP, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SMALLEST = [(n, 200 / comb(2 * n, n)) for n in range(2, 7)]
assert [f"{p:.1f}" for _, p in SMALLEST] == ["33.3", "10.0", "2.9", "0.8", "0.2"]


@figure("f3-08-smallest-chance", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="Five bars for groups of two, three, four, five and six readings. The smallest chance is 33, 10, 2.9, 0.8 and 0.2 "
            "percent. A dashed line at 5 percent lies above the last three bars.")
def smallest_chance(c):
    f = ph.Frame(c, (1.0, 6.7), (0, 40))
    for n, p in SMALLEST:
        c.polygon([f(n - 0.3, 0), f(n + 0.3, 0), f(n + 0.3, p), f(n - 0.3, p)], fill=GAP if p < 5 else tint(GAP, 0.6), color=GAP, width=0.5)
        c.text(f(n, max(p, 4.9)), (f"{p:.0f}" if p >= 10 else f"{p:.1f}") + r"\%", pos="above", gap=3)
        c.text(f(n, 0), f"2 in {comb(2 * n, n)}", pos="below", gap=16, size="footnotesize", color="muted")
        c.text(f(n, 0), f"{n}", pos="below", gap=3)
    c.path([f(1.5, 0), f(6.6, 0)], width=0.8)
    c.path([f(1.5, 5), f(6.6, 5)], width=0.6, dash="dashed", color="muted")
    c.text(f(1.5, 0), "readings", pos="left", gap=2)
