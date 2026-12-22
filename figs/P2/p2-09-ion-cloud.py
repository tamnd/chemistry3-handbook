"""P2, Chapter 9, fig:buf-ion-cloud. The cloud of charge around an ion with one charge and around an ion with two. A scheme."""

import math
import random

from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint

R = 2.6                                                # the edge of the cloud that is drawn
CASES = (("\\mathrm{H_2PO_4^-}", 1, 5, 4), ("\\mathrm{HPO_4^{2-}}", 2, 6, 4))    # the ion, its charge, plus ions, minus ions around it
assert all(z == p - m for _, z, p, m in CASES)         # the cloud holds as much charge as the ion, with the other sign


def around(n, seed, gap):
    """n places in the ring between 1.0 and R - 0.3, with a gap between them."""
    rnd, out = random.Random(seed), []
    while len(out) < n:
        a, r = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(1.15 ** 2, (R - 0.35) ** 2))
        p = (r * math.cos(a), r * math.sin(a))
        if all(math.dist(p, q) > gap for q in out):
            out.append(p)
    return sorted(out, key=lambda p: math.hypot(*p))


@figure("p2-09-ion-cloud", size=(FULL, 2.0), kind="particles",
        alt="Two ions, each in a round cloud of salt ions. Around the ion with one minus charge there are five plus ions and four minus ions. Around "
            "the ion with two there are six and four, and the plus ions stand closer. Water is left out.")
def ion_cloud(c):
    for k, (name, z, plus, minus) in enumerate(CASES):
        x0 = 4.6 + 9.6 * k
        c.circle((x0, 0), R, n=60, fill=tint(ACID, 0.90 - 0.10 * (z - 1)), color=None)
        c.circle((x0, 0), 0.75, n=40, fill=tint(BASE, 0.45), color="ink", width=0.8)
        c.label((x0, 0), name, pos="center", tick=True)
        spots = around(plus + minus, 3 + k, 0.78)
        near = set(range(plus - 1)) | {plus + 1}       # most of the near places belong to plus ions
        for m, (x, y) in enumerate(spots):
            p, sign = (x0 + x, y), m in near
            c.circle(p, 0.24, n=24, fill=tint(ACID if sign else BASE, 0.35), color="ink", width=0.6)
            c.segment((p[0] - 0.12, p[1]), (p[0] + 0.12, p[1]), width=1.0)
            if sign:
                c.segment((p[0], p[1] - 0.12), (p[0], p[1] + 0.12), width=1.0)
        c.text((x0, -3.15), f"{plus} plus and {minus} minus around it", pos="center")
    c.view(0, 18.8, -3.5, 2.75)
