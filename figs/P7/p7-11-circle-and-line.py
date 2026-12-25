"""P7, Chapter 11, fig:imp-circle-and-line. The step beside its layer, with the walk behind it."""

import math

from _p7 import OXIDIZED, page
from _p7_11 import LAYER, LIQUID, STEP, WALK, WATER, computed, impedance, plane, say, sweep, trace

from chb.figlib import FULL, figure

FOOT = LIQUID + STEP - 2 * WALK**2 * LAYER             # where the line for slow waves, drawn backward, meets the axis
assert round(FOOT, 2) == 29.89


@figure("p7-11-circle-and-line", size=(FULL, 3.2), kind="graph",
        alt="A spectrum with equal scales in ohm square centimetres. It begins at 5, makes a half circle with its top at 310 hertz, sinks to a lowest place near 31, and climbs in a straight line at 45 degrees to 71 and 41 at 2 hertz. "
            "A broken line continues it backward to the axis at 29.9.")
def circle(c):
    page(c, FULL, 3.2)
    f = plane(c, 1.6, 1.25, 0.143, (0, 79), (0, 43), range(0, 71, 10), (0, 10, 20, 30, 40))
    trace(c, f, [impedance(nu, walk=WALK) for nu in sweep(1e6, 2, 500)], width=1.7)
    c.segment(f(FOOT, 0), f(FOOT + 25, 25), color="muted", width=0.8, dash="dashed")
    c.circle(f(FOOT, 0), 0.05, width=0.4, fill="ink")
    for nu, pos in ((1000, "right"), (310, "above"), (30, "below left"), (5, "below right"), (3, "below right"), (2, "below right")):
        z = impedance(nu, walk=WALK)
        computed(c, f, z)
        say(c, f(z.real, -z.imag), f"{nu} Hz", pos=pos, gap=5)
    say(c, f(22, 10), "the step", color=OXIDIZED, pos="center", gap=0)
    say(c, f(48, 31), "the walk", color=WATER, pos="center", gap=0)
    c.arc(f(FOOT, 0), 1.15, 0, 45, width=0.7)
    a = math.radians(20)
    say(c, (f(FOOT, 0)[0] + 1.25 * math.cos(a), f(FOOT, 0)[1] + 1.25 * math.sin(a)), "45°", gap=2)
