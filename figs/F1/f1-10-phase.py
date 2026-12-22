"""F1, Chapter 10, fig:wav-phase. Two tones of the same frequency, one ahead by a quarter of a swing."""

import math

from _f1_10 import FIRST, SECOND, TURN, span

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NU = 0.440
QUARTER = 1 / NU / 4
assert round(QUARTER, 2) == 0.57


@figure("f1-10-phase", size=(WIDE, 2.5), kind="graph",
        alt="Two cosine curves with the same height and the same period. The dashed curve has its crest 0.57 ms before the crest of the "
            "solid curve, and starts at zero on its way down.")
def phase(c):
    f = ph.Frame(c, (0, 5), (-1, 1), box=(0, 0, 10.4, 3.6))
    f.axes("t", "s", "ms", "", xticks=range(6), yticks=(-1, 0, 1), yticklabels=("-s_0", "0", "s_0"), xat=0, over=(0.3, 0.75))
    c.curve(f.fn(lambda t: math.cos(TURN * NU * t), n=300), color=FIRST, width=1.5)
    c.curve(f.fn(lambda t: math.cos(TURN * NU * t + math.pi / 2), n=300), color=SECOND, width=1.5, dash="dashed")
    crest = 1 / NU
    for x in (crest - QUARTER, crest):
        c.segment(f(x, 1), f(x, 1.16), color="muted", width=0.5)
    span(c, f(crest - QUARTER, 1.13), f(crest, 1.13), "0.57 ms")
    c.text(f(crest + 0.3, 0.72), "φ = 0", pos="right", gap=2, color=FIRST)
    c.text(f(crest - QUARTER - 0.33, 0.62), "φ = π/2", pos="left", gap=2, color=SECOND)
    c.view(-0.9, 11.6, -0.3, 4.8)
