"""E1, Chapter 12, fig:pil-slow-coat. A net that swells and lets its grains go from the outside to the inside."""

import math

from _e1 import page
from _e1_12 import ACTIVE, WATER, hashed, in_lens, lens, tint, words

from chb.figlib import BACK, FILL, FULL, figure

STEPS = (("at the start", 3.0, 1.55, 1.0), ("after two hours", 3.4, 2.0, 0.72), ("after eight hours", 3.75, 2.45, 0.42))


@figure("e1-12-slow-coat", size=(FULL, 1.7), kind="particles",
        alt="A tablet, cut through, three times. At the start it is full of dark grains in a fine net. After two hours it is larger, its rim has no grains, and some grains are outside in the "
            "water. After eight hours it is larger again, and only the middle still has grains. The net holds in all three.")
def slow(c):
    page(c, FULL, 1.7)
    left = []
    for k, (t, w, h, core) in enumerate(STEPS):
        p = (2.25 + 4.45 * k, 2.35)
        c.path([(p[0] - 2.15, 0.75), (p[0] + 2.15, 0.75), (p[0] + 2.15, 4.0), (p[0] - 2.15, 4.0)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        words(c, p[0], 0.3, t)
        c.path(lens(p, w, h), closed=True, color="ink", width=0.9, fill=tint("#D9C7A0", 0.55 + 0.15 * k), layer=FILL)
        inside = in_lens(p, w, h, rim=0.05)
        for m in (1, -1):
            for j in range(-16, 17):
                line = [(p[0] + 0.22 * j * w / 3.0 + m * s * 0.55, p[1] + s + 0.03 * math.sin(9 * s)) for s in [-1.3 + 0.05 * i for i in range(53)]]
                run = [q for q in line if inside(*q)]
                if len(run) > 1:
                    c.path(run, color="#8A7A5C", width=0.35, layer=FILL)
        core_in = in_lens(p, w * core, h * core, rim=0.08)
        n = 0
        for i in range(26):
            for j in range(18):
                u, v = (i - 12.5) / 13 * w / 2 + 0.05 * hashed(i, j), (j - 8.5) / 9 * h / 2 + 0.05 * hashed(i, j, 2)
                if core_in(p[0] + u, p[1] + v):
                    c.circle((p[0] + u, p[1] + v), 0.052, color=None, fill=ACTIVE, n=12)
                    n += 1
        left.append(n)
        for i in range((0, 26, 60)[k]):
            a, r = 360 * hashed(i, 21 + k), 1.05 + 0.3 * hashed(i, 22)
            q = (p[0] + r * w / 2 * math.cos(math.radians(a)), p[1] + r * h / 2 * math.sin(math.radians(a)) * 1.12)
            if abs(q[0] - p[0]) < 2.08 and 0.82 < q[1] < 3.93 and not in_lens(p, w, h, rim=-0.08)(*q):
                c.circle(q, 0.045, color=None, fill=ACTIVE, n=12)
    assert left[0] > left[1] > left[2] > 0
