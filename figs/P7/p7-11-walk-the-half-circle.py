"""P7, Chapter 11, fig:imp-walk-the-half-circle. The path of the point, and how little it moves at both ends."""

import math

from _p7 import page
from _p7_11 import LIQUID, POINT, STEP, computed, impedance, plane, say, sweep, trace

from chb.figlib import FULL, figure

MIDDLE = LIQUID + STEP / 2


def turned(nu):
    """The part of the half circle that lies between the slow end and the frequency."""
    z = impedance(nu)
    return math.atan2(-z.imag, z.real - MIDDLE) / math.pi


assert turned(3100) - turned(31) > 0.87 and turned(0.31) < 0.001 and turned(310000) > 0.999


@figure("p7-11-walk-the-half-circle", size=(FULL, 2.75), kind="graph",
        alt="A half circle from 5 to 30.7 ohm square centimetres. The part from 31 to 3100 hertz is drawn thick, and it is nearly the whole arc. Points at 31, 100, 310, 1000 and 3100 hertz carry their frequency. "
            "An arrow from the corner of the graph ends at the point for 310 hertz. A curved arrow shows the way of the point for faster waves.")
def walk(c):
    page(c, FULL, 2.75)
    f = plane(c, 1.7, 1.25, 0.31, (0, 35), (0, 16), range(0, 36, 5), (0, 5, 10, 15))
    trace(c, f, [impedance(nu) for nu in sweep(1e6, 0.03)], color="muted", width=0.8)
    trace(c, f, [impedance(nu) for nu in sweep(3100, 31)], width=2.2)
    c.arrow(f(0, 0), f(POINT.real - 0.3, -POINT.imag - 0.22), width=1.1)
    say(c, f(8.6, 5.7), "$Z$", pos="below right", gap=3)
    for nu, pos in ((31, "right"), (100, "above right"), (310, "above"), (1000, "above left"), (3100, "right")):
        computed(c, f, impedance(nu), r=0.09)
        say(c, f(impedance(nu).real, -impedance(nu).imag), f"{nu} Hz", pos=pos, gap=5)
    c.arc(f(MIDDLE, 0), 0.31 * 9.6, 60, 120, width=1.0, arrow="->")
    say(c, f(MIDDLE, 6.6), "faster waves", gap=0, pos="above")
