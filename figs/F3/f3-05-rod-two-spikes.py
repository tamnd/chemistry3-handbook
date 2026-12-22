"""F3, Chapter 5, fig:bud-rod-two-spikes. The shift of the rod as two spikes and as a block."""

from math import sqrt

from _f3_04 import FIRST, SECOND, mean
from _f3_05 import LATER, READ, SPREAD

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

HIGH, LOW = mean(FIRST) / 1000, mean(SECOND) / 1000
MID, HALF = (HIGH + LOW) / 2, (HIGH - LOW) / 2
assert f"{MID:.4f} {HALF:.4f} {HALF / sqrt(3):.4f}" == "0.0678 0.0011 0.0006"


@figure("f3-05-rod-two-spikes", size=(WIDE, 2.0), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two panels over the same axis of magnesium from 0.066 to 0.070 percent. In the first two thin spikes stand at 0.0667 and 0.0689, "
            "and the range of one standard uncertainty is 0.0011 on each side of the middle. In the second a flat block reaches from one to "
            "the other, and the range is 0.0006 on each side.")
def rod_two_spikes(cs):
    for k, (c, u, name) in enumerate(zip(cs, (HALF, HALF / sqrt(3)), ("one round is right", "anywhere between"), strict=True)):
        f = ph.Frame(c, (0.0659, 0.0697), (0, 3.6))
        c.segment(f(0.0659, 0), f(0.0697, 0), width=0.7)
        for t in (0.066, 0.067, 0.068, 0.069):
            c.segment(f(t, 0), f(t, -0.1), width=0.6)
            c.text(f(t, -0.38), f"{t:.3f}", size="footnotesize", pos="center")
        c.text(f(MID, -0.95), "magnesium, in percent", pos="center")
        if k == 0:
            for v in (LOW, HIGH):
                c.polygon([f(v - 0.00002, 0), f(v + 0.00002, 0), f(v + 0.00002, 2.2), f(v - 0.00002, 2.2)], color=READ, fill=READ)
        else:
            c.polygon([f(LOW, 0), f(HIGH, 0), f(HIGH, 1.1), f(LOW, 1.1)], color=READ, fill=tint(READ, 0.7))
        for v, colour in ((LOW, LATER), (HIGH, READ)):
            c.point(f(v, 0), color=colour, r=3.0)
        c.segment(f(MID - u, 2.8), f(MID + u, 2.8), color=SPREAD, width=1.8)
        for s in (-1, 1):
            c.segment(f(MID + s * u, 2.7), f(MID + s * u, 2.9), color=SPREAD, width=1.8)
        c.point(f(MID, 2.8), color=SPREAD, r=2.4)
        c.text(f(MID, 3.25), f"± {u:.4f}", pos="center", color=SPREAD)
        c.caption = name
