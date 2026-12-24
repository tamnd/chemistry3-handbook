"""P7, Chapter 3, fig:com-many-pictures. One, thirty and a thousand moments of the same ion on top of each other. Simulated."""

import math
import random

from _p7 import ANION, CATION, STRUT, ion, page, tint
from _p7_03 import moment, thick

from chb.figlib import BACK, FULL, figure

rng = random.Random(1923)
PILE = [moment(rng) for _ in range(1000)]
TOTALS = [(sum(1 for m in PILE[:n] for q in m if q[0] < 0), sum(1 for m in PILE[:n] for q in m if q[0] > 0)) for n in (1, 30, 1000)]
assert abs(TOTALS[2][0] - 842) < 90 and abs(TOTALS[2][1] - 578) < 75


@figure("p7-03-many-pictures", size=(FULL, 2.45), kind="particles",
        alt="Three rings with a plus ion in the middle. One picture has {} minus and {} plus. Thirty pictures on a pile have {} minus and {} "
            "plus, spread without a visible order. In a pile of a thousand pictures, {} minus and {} plus, the small squares near the middle "
            "are blue for more minus, the squares at the rim are nearly white, and a few with a small plus sign have more plus.".format(*TOTALS[0], *TOTALS[1], *TOTALS[2]))
def pictures(c):
    page(c, FULL, 2.45)
    lam, big, y = thick(0.01), 1.95, 3.15
    k = big / lam
    xs = (2.15, 6.73, 11.31)
    for x, n, (minus, plus) in zip(xs, (1, 30, 1000), TOTALS, strict=True):
        c.text((x, 5.75), STRUT + ("one picture" if n == 1 else f"{n} pictures"))
        c.text((x, 0.75), STRUT + f"{minus} minus, {plus} plus")
        c.circle((x, y), big, color="muted", width=0.9)
    for x, n, r in ((xs[0], 1, 0.17), (xs[1], 30, 0.115)):
        for m in PILE[:n]:
            for s, px, py, _ in m:
                ion(c, x + k * px, y + k * py, s, r, light=n > 1)
    step = big / 5
    for i in range(-5, 5):
        for j in range(-5, 5):
            if math.hypot(i + 0.5, j + 0.5) * step > big * 1.0:
                continue
            more = -sum(q[0] for m in PILE for q in m if i <= q[1] * k / step < i + 1 and j <= q[2] * k / step < j + 1)
            ink = ANION if more > 0 else CATION
            x0, y0 = xs[2] + i * step, y + j * step
            c.path([(x0, y0), (x0 + step, y0), (x0 + step, y0 + step), (x0, y0 + step)], closed=True, color="light", width=0.3,
                   fill=tint(ink, max(0.15, 1 - 0.055 * abs(more))), layer=BACK)
            if more < 0:
                m = (x0 + step / 2, y0 + step / 2)
                c.segment((m[0] - 0.07, m[1]), (m[0] + 0.07, m[1]), color=CATION, width=0.5)
                c.segment((m[0], m[1] - 0.07), (m[0], m[1] + 0.07), color=CATION, width=0.5)
    for x in xs:
        ion(c, x, y, 1, 0.2)
    c.text((xs[2], 0.28), STRUT + "blue: more minus; with a +: more plus")
