"""M3, Chapter 13. A crack in an invented part with two marked lengths, for a check question."""

from _m3 import CRACK, curve, page, plot, ring, says, words
from _m3_13 import ALU, grown

from chb.figlib import FULL, figure


@figure("m3-13-check-when-to-look", size=(FULL, 2.9), kind="graph",
        alt="Graph of the half length of a crack against the number of loads. The curve starts at 1.5 millimetres, reaches 2 "
            "millimetres at 60,000 loads, where a mark says surely found, and 20 millimetres at 210,000 loads, where a mark says "
            "too long.")
def views(c):
    page(c, FULL, 2.9)
    b = 150e3 / (1 / 2 - 1 / 20)
    a0 = 1 / (1 / 2 + 60e3 / b)
    f = lambda u: grown(1000 * u, a0, b)
    assert abs(f(60) - 2) < 1e-9 and abs(f(210) - 20) < 1e-9
    at = plot(c, (1.6, 1.6, 12.6, 6.1), (0, 240), (0, 25), range(0, 241, 30), (0, 5, 10, 15, 20, 25), "number of loads, in thousands", "half length of the crack in mm", grid=True)
    curve(c, at, f, 0, 212.4, colour=ALU, width=2.2, n=300)
    for u, t, dy in ((60, "surely found", 0.55), (210, "too long", 0)):
        x, y = at(u, f(u))
        c.segment((x, 1.6), (x, y), color=CRACK, width=1.1, dash="dashed")
        ring(c, x, y, colour=CRACK, r=0.12)
        words(c, x - (0.2 if not dy else 0), y + dy, t, pos="left" if not dy else "center", colour=CRACK)
    says(c, 13.3, 0.25, "invented")
