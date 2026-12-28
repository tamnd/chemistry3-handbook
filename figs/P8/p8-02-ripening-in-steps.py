"""Forty drops of water in air. Each one grows or shrinks with d(r³)/dt = 3 (r/r_c - 1), and r_c is the mean radius, which keeps
the total volume when the drops are far apart. Seed 5 for the sizes, seed 8 for the places."""

import math
import random

from _p8 import EDGE, GREY, STRUT, WATER, page, tint

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


def ripen(n=40, seed=5, marks=(0, 1, 3, 12), spread=0.3, h=2e-4):
    rnd = random.Random(seed)
    r = [max(0.35, rnd.gauss(1, spread)) for _ in range(n)]
    m = sum(r) / n
    r = [a / m for a in r]
    total, t, k, out = sum(a ** 3 for a in r), 0.0, 0, []
    while k < len(marks):
        if t >= marks[k] - 1e-9:
            out.append(list(r))
            k += 1
            continue
        live = [a for a in r if a > 0]
        mean = sum(live) / len(live)
        new = [0.0 if a <= 0 else a ** 3 + 3 * h * (a / mean - 1) for a in r]
        new = [b ** (1 / 3) if b > 1e-4 else 0.0 for b in new]
        s = (total / sum(a ** 3 for a in new)) ** (1 / 3)
        r = [a * s for a in new]
        t += h
    return out, total


@figure("p8-02-ripening-in-steps", size=(FULL, 2.2), kind="particles",
        alt="Four square boxes with round drops. At the start there are 40 small drops, then 20, then 11, and at the end 5 large ones. "
            "The drops that are left stay at their places and get larger.")
def steps(c):
    page(c, FULL, 2.2)
    out, total = ripen()
    assert [sum(1 for a in r if a > 0) for r in out] == [40, 20, 11, 5]
    assert all(abs(sum(a ** 3 for a in r) / total - 1) < 1e-3 for r in out)
    w, k = 3.05, 0.155
    big = [max(r[i] for r in out) for i in range(40)]
    rnd = random.Random(8)
    at = {}
    for i in sorted(range(40), key=lambda j: -big[j]):
        for _ in range(20000):
            m = k * big[i] + 0.04
            p = (rnd.uniform(m, w - m), rnd.uniform(m, w - m))
            if all(math.hypot(p[0] - at[j][0], p[1] - at[j][1]) > k * (big[i] + big[j]) + 0.02 for j in at):
                at[i] = p
                break
        else:
            raise ValueError("no place left")
    for n, (r, t) in enumerate(zip(out, (0, 1, 3, 12), strict=True)):
        x, y = 0.35 + 3.22 * n, 1.75
        c.rounded_rect(x, y, x + w, y + w, 0.04, color=GREY, width=0.9)
        for i, a in enumerate(r):
            if a > 0:
                c.circle((x + at[i][0], y + at[i][1]), k * a, color=EDGE, width=0.9, fill=tint(WATER, 0.6), layer=FILL)
        c.text((x + w / 2, 1.3), STRUT + f"time {t}")
        c.text((x + w / 2, 0.8), STRUT + f"{sum(1 for a in r if a > 0)} drops", color=EDGE)
