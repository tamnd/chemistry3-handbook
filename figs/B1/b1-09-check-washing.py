"""B1, Chapter 9, fig:inh-check-wash. Three brakes from the start, washed away at 30 minutes: which one stays?"""

import math

from _b1 import page
from _b1_03 import graph
from _b1_08 import plain, say
from chb.figlib import FULL, figure

WASH, END = 30, 90
FALL_A, OPEN_A, HALF_B = 0.11, 0.035, 10


@figure("b1-09-check-washing", size=(FULL, 2.9), kind="graph",
        alt="The rate as a share of the full rate against time from 0 to 90 minutes, washed at 30 minutes. A falls along a curve to 0.25 and climbs slowly afterwards to 0.91. B falls along a curve through 0.5 at 10 minutes and 0.125 at 30 minutes and stays there. "
            "C drops at once to 0.6 and is back at 1 at once after washing.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.35, 1.35, 9.3, 5.0, (0, END), (0, 1.05), (0, 10, 20, 30, 40, 50, 60, 70, 80, 90), (0, 0.25, 0.5, 0.75, 1), "time in minutes", "rate as a share of the full rate", fx=plain, fy=plain)
    c.segment(at(WASH, 0), at(WASH, 1.05), color="ink", width=1.0, dash="dashed")
    say(c, (at(WASH, 0)[0], at(0, 0.055)[1]), "washed", "right", "ink", gap=3)
    # A: hit with the rate constant 0.11 per minute, and opened again with 0.035 per minute
    even = OPEN_A / (FALL_A + OPEN_A)

    def a(t):
        low = even + (1 - even) * math.exp(-(FALL_A + OPEN_A) * min(t, WASH))
        return low if t <= WASH else 1 - (1 - low) * math.exp(-OPEN_A * (t - WASH))

    def b(t):
        return 0.5 ** (min(t, WASH) / HALF_B)
    assert abs(b(WASH) - 0.125) < 1e-12 and a(WASH) > 2 * b(WASH) and a(END) > 0.9
    steps = [END * k / 270 for k in range(271)]
    c.path([at(t, a(t)) for t in steps], color="#0F6868", width=2.2)
    c.path([at(t, b(t)) for t in steps], color="#C2410C", width=2.2)
    c.path([at(0, 1), at(0.3, 0.6), at(WASH, 0.6), at(WASH + 0.3, 1), at(END, 1)], color="#1D4ED8", width=2.2, dash="dashed")
    x = at(END, 0)[0] + 0.15
    for y, name, ink in ((a(END), "A", "#0F6868"), (b(END), "B", "#C2410C"), (1, "C", "#1D4ED8")):
        c.text((x, at(0, y)[1]), rf"\textit{{{name}}}", pos="right", color=ink, gap=2)
