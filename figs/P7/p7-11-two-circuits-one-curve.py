"""P7, Chapter 11, fig:imp-two-circuits-one-curve. Different parts, the same spectrum."""

import math

from _p7 import page
from _p7_11 import LAYER, LIQUID, MARK, STEP, capacitor, impedance, plane, resistor, say, sweep, trace

from chb.figlib import FULL, figure

RA = LIQUID + STEP
RB = LIQUID * RA / STEP
CB = LAYER * (STEP / RA) ** 2


def other(nu):
    """A resistor beside a way that has a resistor and a layer in a row."""
    return 1 / (1 / RA + 1 / (RB + 1 / (1j * 2 * math.pi * nu * CB)))


assert (round(RA, 1), round(RB, 2), round(CB * 1e6, 1)) == (30.7, 5.97, 14.0)
assert all(abs(other(nu) - impedance(nu)) < 1e-9 for nu in sweep(1e6, 0.01))


@figure("p7-11-two-circuits-one-curve", size=(FULL, 2.6), kind="map",
        alt="Left, above: a circuit with 5.0 in a row with a pair side by side, 25.7 and 20 microfarads. Left, below: a circuit with 30.7 beside a way with 5.97 and 14.0 microfarads in a row. "
            "Right: the half circle of the first as a line, and the points of the second on it.")
def two(c):
    page(c, FULL, 2.6)

    def ends(y, x0=0.3, x1=5.7):
        for x in (x0, x1):
            c.circle((x, y), 0.06, width=0.9, fill="white", layer=MARK)
    y = 5.0
    c.segment((0.3, y), (2.3, y), width=1.0)
    c.path([(3.62, y + 0.55), (2.3, y + 0.55), (2.3, y - 0.55), (5.1, y - 0.55), (5.1, y + 0.55), (3.78, y + 0.55)], width=1.0)
    c.segment((5.1, y), (5.7, y), width=1.0)
    ends(y)
    resistor(c, 1.3, y)
    capacitor(c, 3.7, y + 0.55)
    resistor(c, 3.7, y - 0.55)
    say(c, (1.3, y + 0.15), "5.0", pos="above", gap=2)
    say(c, (4.0, y + 0.55), "20 µF", pos="above right", gap=2)
    say(c, (3.7, y - 0.7), "25.7", pos="below", gap=2)
    y = 2.1
    c.path([(3.82, y + 0.55), (1.0, y + 0.55), (1.0, y - 0.55), (5.0, y - 0.55), (5.0, y + 0.55), (3.98, y + 0.55)], width=1.0)
    c.segment((0.3, y), (1.0, y), width=1.0)
    c.segment((5.0, y), (5.7, y), width=1.0)
    ends(y)
    resistor(c, 2.1, y + 0.55)
    capacitor(c, 3.9, y + 0.55)
    resistor(c, 3.0, y - 0.55)
    say(c, (2.1, y + 0.7), "5.97", pos="above", gap=2)
    say(c, (3.9, y + 0.8), "14.0 µF", pos="above", gap=2)
    say(c, (3.0, y - 0.7), "30.7", pos="below", gap=2)
    f = plane(c, 7.2, 1.6, 0.175, (0, 34), (0, 17), (0, 10, 20, 30), (0, 10))
    trace(c, f, [impedance(nu) for nu in sweep(1e6, 0.03)], width=1.5)
    for k in range(-8, 9):
        z = other(310 * 10 ** (k / 4))
        c.circle(f(z.real, -z.imag), 0.08, color="ink", width=0.9, fill="white", layer=MARK)
    c.segment((7.3, 5.9), (7.9, 5.9), color="accent", width=1.5)
    say(c, (7.95, 5.9), "above", gap=2)
    c.circle((9.9, 5.9), 0.08, width=0.9, fill="white", layer=MARK)
    say(c, (10.0, 5.9), "below", gap=2)
