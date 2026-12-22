"""P1, Chapter 1, fig:ato-air-and-grains. Air over the ground and grains in water thin out by the same rule."""

import math
import random

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure

N = 160


def column(c, x0, w, high, colour, seed, r):
    """N dots whose heights follow the rule that each step of one half height leaves half of them. high is that step."""
    rnd = random.Random(seed)
    ys = [-high / math.log(2) * math.log(1 - (i + 0.5) / N) for i in range(N)]
    assert [sum(k * high <= y < (k + 1) * high for y in ys) for k in range(4)] == [80, 40, 20, 10]
    near = []
    for y in ys:
        if y > 4 * high - r:
            continue
        for _ in range(400):
            x = x0 + r + (w - 2 * r) * rnd.random()
            if all(math.dist((x, y), q) > 2.1 * r for q in near):
                break
        near.append((x, max(y, r)))
        c.circle(near[-1], r, fill=colour, color=None)


@figure("p1-01-air-and-grains", size=(FULL, 3.4), kind="graph",
        alt="Two tall columns side by side, each with many dots at the bottom and few at the top. Lines cut both into four "
            "equal steps with 50, 25, 12.5 and 6.25 percent of the dots. The steps are 5.9 km for air and 29 micrometres "
            "for the grains.")
def air_and_grains(c):
    h, w = 1.85, 3.6
    for x0, colour, seed, step, name in ((0.0, MARK, 3, ("5.9 km", "11.8 km", "17.7 km", "23.6 km"), "air above the ground"),
                                         (6.6, GRAIN, 8, ("29 µm", "59 µm", "88 µm", "117 µm"), "grains in water")):
        c.path([(x0, 4 * h), (x0, 0), (x0 + w, 0), (x0 + w, 4 * h)], width=1.0)
        column(c, x0, w, h, colour, seed, 0.075)
        for k in range(1, 5):
            c.segment((x0, k * h), (x0 + w, k * h), color="muted", dash="dashed", width=0.7)
            c.text((x0 - 0.15, k * h), step[k - 1], pos="left")
        c.text((x0 - 0.15, 0.0), "0", pos="left")
        c.text((x0 + w / 2, -0.45), name)
    for k, share in enumerate(("50", "25", "12.5", "6.25")):
        c.label((6.6 + w + 0.25, (k + 0.5) * h), share + r"\,\%", pos="right")
