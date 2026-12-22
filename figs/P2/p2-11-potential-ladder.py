"""P2, Chapter 11, fig:ele-potential-ladder. Twenty half-reactions at the height of their standard potentials."""

from _p2_11 import ELECTRON
from _p2_11_table import E0, HALVES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def spread(values, gap):
    """Places of the labels: each at least `gap` below the one before, and as near to its value as this allows."""
    y = list(values)
    for _ in range(4000):
        moved = False
        for i in range(len(y) - 1):
            d = gap - (y[i] - y[i + 1])
            if d > 1e-6:
                y[i] += d / 2
                y[i + 1] -= d / 2
                moved = True
        if not moved:
            break
    return y


@figure("p2-11-potential-ladder", size=(FULL, 3.6), kind="graph",
        alt="A vertical scale from minus three volts at the top to plus three volts at the bottom, with twenty rungs. "
            "On the left of each rung is what takes electrons, on the right what it becomes. Sodium is at the top with "
            "minus 2.71 volts, then magnesium, aluminium, zinc and iron; hydrogen is at zero; copper, iodine, silver, "
            "oxygen, chlorine and hydrogen peroxide are below, and fluorine is at the bottom with plus 2.89 volts.")
def ladder(c):
    k = -1.55                                                                # units of the drawing for one volt
    c.arrow((0, -2.95 * k), (0, 3.2 * k), width=0.9)
    c.arrow((3.4, -2.95 * k), (3.4, 3.2 * k), width=0.9)
    keys = list(reversed(E0))
    places = spread([k * E0[n] for n in keys], 0.475)
    for n, y in zip(keys, places, strict=True):
        e = k * E0[n]
        zero = n == "H"
        c.segment((0, e), (3.4, e), width=1.6 if zero else 0.8, color="ink" if zero else "muted")
        c.segment((-0.55, y), (0, e), color="muted", width=0.4)
        c.segment((3.4, e), (3.95, y), color="muted", width=0.4)
        c.label((-0.65, y), ch.tex(HALVES[n][3]), pos="left", gap=0, size="footnotesize")
        c.label((4.05, y), ch.tex(HALVES[n][4]), pos="right", gap=0, size="footnotesize")
        c.text((6.6, y), f"{E0[n]:.2f}".replace("-", "−") if not zero else "0", pos="left", gap=0, size="footnotesize")
    c.text((6.6, 5.15), "$E^\\circ$ in V", pos="left", gap=0)
    c.text((-0.65, 5.15), "takes electrons", pos="left", gap=0)
    c.text((4.05, 5.15), "gives", pos="right", gap=0)
    c.arrow((-4.6, 2.4), (-4.6, -2.4), color=ELECTRON, width=1.2)
    c.text((-4.9, 0.25), "pulls", pos="left", gap=0, color=ELECTRON)
    c.text((-4.9, -0.25), "harder", pos="left", gap=0, color=ELECTRON)
    c.arrow((8.2, -2.4), (8.2, 2.4), color=ELECTRON, width=1.2)
    c.text((8.5, 0.25), "gives", pos="right", gap=0, color=ELECTRON)
    c.text((8.5, -0.25), "more easily", pos="right", gap=0, color=ELECTRON)
