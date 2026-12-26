"""I2, Chapter 7, fig:hmp-three-holes. Three metal ions with their oxygen neighbours from three crystals, without names."""

import math

from _i2_04 import model
from _i2_07 import page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-problem-three-holes", size=(FULL, 2.65), aspect="auto", kind="crystal",
        alt="Three metal ions M with oxygen round them. A: six at 199.3 pm. B: four at 193.2 and two at 228.4 pm, above and below. C: four at 196.0 pm, a tetrahedron pressed flat, with two angles of 122 and four of 103 degrees.")
def three_holes(c):
    page(c, FULL, 2.65)
    r, a = 196.0, math.radians(61.2)
    flat = [("O", (r * math.sin(a) * s, 0, r * math.cos(a))) for s in (1, -1)] + [("O", (0, r * math.sin(a) * s, -r * math.cos(a))) for s in (1, -1)]
    six = [("O", tuple(199.3 * s * u for u in e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) for s in (1, -1)]
    long = [("O", tuple(f * s * u for u in e)) for e, f in (((1, 0, 0), 193.2), ((0, 1, 0), 193.2), ((0, 0, 1), 228.4)) for s in (1, -1)]
    for k, (atoms, one, two) in enumerate(((six, "six at 199.3 pm", ""), (long, "four at 193.2 pm,", "two at 228.4 pm"), (flat, "four at 196.0 pm,", "angles 122 and 103 degrees"))):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.25, 6.6)
        say(c, x0 + 0.35, 6.15, "ABC"[k], pos="right", bold=True)
        model(c, (x0 + 2.12, 3.75), "M", atoms, 30, 16, 0.0088, rm=0.38, r=0.33)
        say(c, x0 + 2.12, 1.0 if two else 0.8, one)
        if two:
            say(c, x0 + 2.12, 0.5, two)
