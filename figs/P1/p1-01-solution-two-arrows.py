"""P1, Chapter 1, fig:ato-solution-two-arrows. The distance, one step at the angle theta, and the opposite step."""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import WIDE, figure

D, A, TH = 5.0, 2.0, math.radians(50)
NEW = (D + A * math.cos(TH), A * math.sin(TH))
BACK = (D - A * math.cos(TH), -A * math.sin(TH))
mean = (NEW[0] ** 2 + NEW[1] ** 2 + BACK[0] ** 2 + BACK[1] ** 2) / 2
assert abs(mean - (D ** 2 + A ** 2)) < 1e-12              # the two steps together: the last term is gone


@figure("p1-01-solution-two-arrows", size=(WIDE, 2.4), kind="drawing",
        alt="A long arrow d from the start to the right. From its tip a short arrow a goes up to the right at the angle "
            "theta, and a dashed one of the same length goes the opposite way. Dashed lines show the parts a cos theta and "
            "a sin theta.")
def two_arrows(c):
    c.arrow((0, 0), (D, 0), color=MARK, width=1.6)
    c.segment((D, 0), (NEW[0] + 1.0, 0), color="muted", width=0.8)
    c.arrow((D, 0), NEW, color=GRAIN, width=1.6)
    c.arrow((D, 0), BACK, color=GRAIN, width=1.4, dash="dashed")
    c.segment(NEW, (NEW[0], 0), color="muted", dash="dashed", width=0.9)
    c.arrow((0, 0), NEW, color="ink", width=1.1)
    c.angle((D, 0), (D + 1, 0), NEW, label=r"\theta", r=16.0)
    c.label((2.3, -0.3), "d", pos="center", color=MARK)
    c.label((D + 0.35, 1.05), "a", pos="center", color=GRAIN)
    c.label((D + A * math.cos(TH) / 2, -0.35), r"a\cos\theta", pos="center")
    c.label((NEW[0] + 0.12, NEW[1] / 2), r"a\sin\theta", pos="right")
    c.text((2.4, 1.05), "new distance")
    c.text((BACK[0] - 0.15, BACK[1] + 0.2), "the opposite step, as likely", pos="left", color=GRAIN)
    c.point((0, 0), r=2.4)
    c.text((-0.15, 0.3), "start", pos="left")
