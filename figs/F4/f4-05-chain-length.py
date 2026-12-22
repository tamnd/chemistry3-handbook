"""F4, Chapter 5, fig:ske-chain. A stretched chain of 18 carbons on a ruler, and the step that repeats."""

import math

import numpy as np
from _f4_skel import COUNT, MARK, page

from chb.figlib import FULL, figure

BOND, ANGLE = 1.53, math.degrees(math.acos(-1 / 3))
STEP = BOND * math.sin(math.radians(ANGLE / 2))
UP = BOND * math.cos(math.radians(ANGLE / 2))
assert (round(ANGLE, 2), round(STEP, 2), round(17 * STEP, 1)) == (109.47, 1.25, 21.2)
S = 0.5                                             # centimetres of the page for one angstrom


@figure("f4-05-chain-length", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A zigzag of 18 carbons over a ruler in angstroms. It starts at 0 and ends at 21.2. A larger drawing of two bonds shows how "
            "the step comes about: a bond of 1.53 angstroms and an angle of 109.5 degrees give a step of 1.25 angstroms along the chain.")
def chain_length(c):
    page(c, FULL, 2.2)
    x0, y0 = 1.25, 1.55
    pts = [(x0 + S * k * STEP, y0 + S * UP * (k % 2)) for k in range(18)]
    c.path(pts, width=1.4)
    for p in pts:
        c.point(p, r=1.7, color=MARK)
    c.segment((x0, 0.95), (x0 + 24 * S, 0.95), width=0.9)
    for k in range(0, 25):
        c.segment((x0 + k * S, 0.95), (x0 + k * S, 0.95 - (0.16 if k % 5 == 0 else 0.09)), width=0.8)
        if k % 5 == 0:
            c.label((x0 + k * S, 0.55), str(k), pos="center", size="footnotesize", tick=True)
    c.text((x0 + 24 * S - 0.35, 0.5), "Å")
    end = pts[-1][0]
    c.segment((end, y0 + S * UP - 0.12), (end, 0.95), color=COUNT, dash="dashed", width=1.0)
    c.text((end + 0.12, 1.45), "21.2 Å", color=COUNT, pos="right")
    big = 1.3
    a, b, d = np.array([4.2, 3.3]), np.array([4.2 + big * STEP, 3.3 + big * UP]), np.array([4.2 + 2 * big * STEP, 3.3])
    c.path([a, b, d], width=1.6)
    for p in (a, b, d):
        c.circle(p, 0.1, fill=MARK, color=MARK)
    c.angle(b, a, d, r=13, color="ink")
    c.text((b[0], b[1] - 0.72), "109.5°")
    c.text(((a[0] + b[0]) / 2 - 0.18, (a[1] + b[1]) / 2 + 0.2), "1.53 Å", pos="left")
    c.segment((a[0], 2.95), (b[0], 2.95), color=COUNT, width=1.2)
    for x in (a[0], b[0]):
        c.segment((x, 2.85), (x, 3.05), color=COUNT, width=1.2)
    c.text(((a[0] + b[0]) / 2, 2.68), "1.25 Å", color=COUNT)
    c.text((9.3, 4.0), "each bond goes 1.25 Å forward,", pos="center")
    c.text((9.3, 3.5), "and there are 17 bonds", pos="center")
