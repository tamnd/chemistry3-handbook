"""F1, Chapter 6, fig:var-contour-map. The surface of the gas as a map with lines of equal pressure."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, P0, R, SURF, T0, V0

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-06-contour-map", size=(WIDE, 2.9), kind="graph",
        alt="A map with the temperature from 200 to 400 kelvin across and the volume from 10 to 30 litres upward. Straight lines of "
            "equal pressure from 0.75 to 3.00 bar cross it. They climb to the right and lie close together at the bottom right. Through "
            "the point 300 kelvin and 20 litres go three arrows: to the right with V held, upward with T held, and along the "
            "line of equal pressure, 1.25 bar, with p held.")
def contour_map(c):
    f = ph.Frame(c, (200, 400), (10, 30), box=(0, 0, 8.4, 5.4))
    f.axes("T", "V", "K", "L", xticks=(200, 250, 300, 350, 400), yticks=(10, 15, 20, 25, 30), grid=False)
    for bar in (0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0):
        ends = [q for q in ((200, R * 200 / bar), (bar * 10 / R, 10), (400, R * 400 / bar), (bar * 30 / R, 30))
                if 199.9 <= q[0] <= 400.1 and 9.99 <= q[1] <= 30.01]
        a, b = min(ends), max(ends)
        near = bar == 1.25
        c.segment(f(*a), f(*b), color=HOLD_P if near else SURF, width=1.5 if near else 1.0)
        c.text(f(*b), f"{bar:.2f}", pos="above" if b[1] > 29.9 else "right", size="footnotesize", color=HOLD_P if near else SURF)
    at = f(T0, V0)
    c.arrow(at, f(328, V0), color=HOLD_V, width=2.0)
    c.arrow(at, f(T0, 25.2), color=HOLD_T, width=2.0)
    c.arrow(at, f(340, 340 * R / P0), color=HOLD_P, width=2.0)
    c.point(at, r=2.4)
    c.text(f(329, V0), "$V$ held", pos="right", color=HOLD_V, gap=1)
    c.text(f(T0, 25.4), "$T$ held", pos="above left", color=HOLD_T, halo=True, gap=1)
    c.text(f(342, 342 * R / P0), "$p$ held", pos="above left", color=HOLD_P, halo=True, gap=3)
    c.text(f(400, 28.4), "$p$ (bar)", pos="right", color=SURF)
