"""F3, Chapter 8, fig:two-all-fillings. All fifteen fillings on one axis."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, M_AIR, M_MADE, MADE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def heap(values, step):
    """Dots that would touch are put on top of each other: (value, place in the pile)."""
    out = []
    for v in sorted(values):
        k = 0
        while any(j == k and abs(v - w) < step for w, j in out):
            k += 1
        out.append((v, k))
    return out


@figure("f3-08-all-fillings", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="One axis from 2.297 to 2.312 grams. Eight dots of nitrogen from compounds lie spread between 2.298 and 2.302 grams. "
            "Seven dots of nitrogen from air lie close together at 2.310 grams. The space between is empty, and an arrow "
            "marks the gap of 0.0106 grams between the two means.")
def all_fillings(c):
    f = ph.Frame(c, (2.2966, 2.3124), (0, 5))
    c.path([f(2.297, 0), f(2.312, 0)], width=0.8)
    for k in range(8):
        t = 2.298 + 0.002 * k
        c.tick(f(t, 0))
        c.text(f(t, 0), f"{t:.3f}", pos="below", gap=3)
    c.text(f(2.3045, -1.35), "mass of the gas in the globe, g", pos="center")
    for values, m, colour, words in ((COMPOUNDS, M_MADE, MADE, "from compounds"), (FROM_AIR, M_AIR, AIR, "from air")):
        for v, k in heap(values, 0.00019):
            c.point(f(v, 0.45 + 0.6 * k), color=colour, r=2.6)
        c.path([f(m, 0), f(m, 3.5)], color=colour, width=1.3)
        c.text(f(m, 4.55), words, pos="center", color=colour)
    c.arrow(f(M_MADE, 3.2), f(M_AIR, 3.2), color=GAP, width=1.2, both=True)
    c.text(f((M_MADE + M_AIR) / 2, 3.2), "gap 0.0106 g", pos="above", color=GAP)
