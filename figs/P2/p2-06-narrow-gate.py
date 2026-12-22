"""P2, Chapter 6, fig:fas-narrow-gate. A drawing: the gate alone sets how many get through in a minute."""

import random

from _p2_06 import MARK

from chb.figlib import BACK, FULL, figure

W, GATE = 1.6, 0.34                                    # half the width of the road and of the gate
R_WALKER = 0.2


def places(x0, x1, n, seed):
    """n places on the road that are apart from each other."""
    rnd = random.Random(seed)
    out = []
    while len(out) < n:
        p = (rnd.uniform(x0, x1), rnd.uniform(-W + 0.35, W - 0.35))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (2.35 * R_WALKER) ** 2 for q in out):
            out.append(p)
    return out


@figure("p2-06-narrow-gate", size=(FULL, 1.7), kind="drawing",
        alt="A road seen from above. It is wide, but at one place a wall leaves only a narrow gate. Many walkers stand "
            "close together before the gate, one is in it, and few walk on the wide road behind it.")
def narrow_gate(c):
    c.path([(0, -W), (15, -W), (15, W), (0, W)], color=None, fill="light!35", closed=True, layer=BACK)
    for y in (-W, W):
        c.path([(0, y), (15, y)], width=0.9)
    for s in (-1, 1):
        c.path([(7.3, s * W), (7.3, s * GATE), (7.7, s * GATE), (7.7, s * W)], closed=True, fill="ink", width=0.6)
    for p in [*places(2.4, 6.9, 34, 3), *places(0.3, 1.9, 3, 5), (7.5, 0), (9.2, 0.5), (11.4, -0.6), (13.8, 0.7)]:
        c.circle(p, R_WALKER, color=MARK, fill=MARK, width=0.5)
    c.text((7.5, W), "a narrow gate", pos="above")
    c.text((1.5, -W), "a wide road", pos="below")
    c.arrow((12.6, -W - 0.4), (14.8, -W - 0.4))
