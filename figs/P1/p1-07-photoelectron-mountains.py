"""P1, Chapter 7, fig:per-photoelectron-mountains. The spectra of the first eighteen elements, one behind the other."""

import math

from _p1_07 import LEVELS, RIDGE, fill, peak, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

X, TOP, STEP, HIGH = 11.0, 3.6, 0.42, 0.19
HI, LO = 6000, 3


@figure("p1-07-photoelectron-mountains", size=(FULL, 3.6), kind="spectrum",
        alt="Eighteen spectra behind each other, hydrogen in front and argon at the back, with the depth on a log axis and "
            "the deep levels at the left. The peaks of one name form a ridge that runs to the left. The ridge 1s starts at "
            "hydrogen, 2s at lithium, 2p at boron, 3s at sodium and 3p at aluminium.")
def mountains(c):
    a, b = math.log10(HI), math.log10(LO)
    starts = {}
    for z in range(18, 0, -1):
        s = el.SYMBOLS[z - 1]
        assert el.element(s).number == z
        y = STEP * (z - 1)
        f = ph.Frame(c, (a, b), (0, 10), box=(0, y, X, y + 10 * HIGH))
        c.segment(f(a, 0), f(b, 0), width=0.5, color="light")
        held = fill(z)
        for name, (e, _) in LEVELS[s].items():
            peak(f, e, held[name], colour=RIDGE[name], s=0.02, under=tint(RIDGE[name], 0.72))
            starts[name] = (z, f(math.log10(e), held[name]))
        c.label((X + 0.2, y), rf"{z}\ \mathrm{{{s}}}", pos="right", size="footnotesize", tick=True)
    assert [starts[k][0] for k in RIDGE] == [1, 3, 5, 11, 13]
    f = ph.Frame(c, (a, b), (0, 1), box=(0, -0.25, X, 1))
    c.segment(f(a, 0), f(b, 0), width=0.7)
    for t in (5000, 1000, 500, 100, 50, 10, 5):
        c.tick(f(math.log10(t), 0), (0, 1), length=4)
        c.label(f(math.log10(t), 0), f"{t}", pos="below", size="footnotesize", gap=3, tick=True)
    c.text((X / 2, -0.95), "depth of the level (eV), log scale", pos="center")
    for name, (_, p) in starts.items():
        c.label((p[0] + 0.12, p[1] - 0.02), rf"\mathrm{{{name}}}", pos="right", color=RIDGE[name], gap=1, halo=True)
    c.view(-0.2, X + 1.3, -1.25, STEP * 17 + 8 * HIGH)
