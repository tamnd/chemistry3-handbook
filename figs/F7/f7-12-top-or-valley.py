"""F7, Chapter 12, fig:brk-top-or-valley. A bowl with a ball in it and a dome with a ball on it."""

import math

import numpy as np
from _f7_12 import MIRROR, TURN, WRONG, page, paint, tint

from chb.figlib import FULL, figure


@figure("f7-12-top-or-valley", size=(FULL, 2.8), kind="drawing",
        alt="Two round surfaces. Left, a bowl with a ball at its lowest point. Right, a dome with a ball on its highest point.")
def two(c):
    page(c, FULL, 2.8)
    for mid, s, color in (((3.4, 2.2), 1, TURN), ((10.0, 4.6), -1, MIRROR)):
        parts = []

        def spot(r, t, mid=mid, s=s):
            y = r * math.sin(t)
            return (mid[0] + 2.35 * r * math.cos(t), mid[1] + 0.8 * y + s * 2.3 * r * r), y
        rs, ts = np.linspace(0, 1, 9), np.linspace(0, 2 * math.pi, 41)
        for i in range(8):
            for j in range(40):
                q = [spot(rs[i + a], ts[j + b]) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
                depth = -sum(d for _, d in q)
                parts.append((depth, lambda q=q, i=i, color=color, s=s, d=depth: c.path([a for a, _ in q], closed=True, fill=tint(color, 0.35 + 0.07 * i), color="white", width=0.4, opacity=0.5 if s > 0 and d > 0 else 0.86)))
        low = [t for t in parts if t[0] < 0]
        paint(low if s > 0 else [])
        if s > 0:
            c.circle((mid[0], mid[1] + 0.2), 0.22, fill=WRONG, color="white", width=0.8)
        paint([t for t in parts if t[0] >= 0] if s > 0 else [])
        if s < 0:
            paint(parts)
            c.circle((mid[0], mid[1] + 0.24), 0.22, fill=WRONG, color="white", width=0.8)
        c.text((mid[0], 0.4), "a valley" if s > 0 else "a top", size="small", tick=True)
