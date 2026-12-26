"""O2, Chapter 9, fig:bnz-lonsdale. X-rays, a crystal, spots, and the ring that fits to them. The spots are a drawing and not a measured plate."""

import math

import numpy as np
from _o2_09 import BRICK, corners, page, sticks, words

from chb.figlib import FULL, figure, tint

H = 2.45


@figure("o2-09-lonsdale-1929", size=(FULL, H), aspect="auto", kind="story",
        alt="From left to right: a beam of X-rays goes into a crystal, and thin beams leave it and make dark spots on a plate. From the plate an arrow leads to a flat ring of six carbon atoms, "
            "each with a CH3 group.")
def lonsdale(c):
    page(c, FULL, H)
    mid = 3.35
    beam = "#7C3AED"
    c.path([(0.3, mid), (2.05, mid)], color=beam, width=2.2, arrow="->")
    words(c, 1.0, mid + 0.45, "X-rays", beam)
    c.polygon([(2.2, mid - 0.45), (2.75, mid - 0.7), (3.3, mid - 0.4), (3.3, mid + 0.45), (2.75, mid + 0.7), (2.2, mid + 0.4)], fill=tint(BRICK, 0.8), color=BRICK, width=1.2)
    c.path([(2.75, mid - 0.7), (2.75, mid + 0.7)], color=BRICK, width=0.8)
    words(c, 2.75, 1.35, "a crystal")
    plate = [(5.6, 1.75), (6.9, 2.4), (6.9, 5.15), (5.6, 4.5)]
    at = lambda u, v: np.array([6.25 + 0.65 * u, 3.45 + 0.325 * u + 1.375 * v])  # noqa: E731
    c.polygon(plate, fill=tint("muted", 0.82), color="ink", width=1.1)
    spots = [(0.0, 0.0, 0.1)]
    for ring, n, size in ((0.38, 6, 0.075), (0.66, 6, 0.06), (0.8, 6, 0.045)):
        for k in range(n):
            a = 2 * math.pi * k / n + (math.pi / 6 if ring == 0.66 else 0)
            spots.append((ring * math.cos(a), ring * math.sin(a), size))
    for u, v, s in spots:
        q = at(u, v)
        c.circle(q, s, n=24, fill="ink", color=None)
        if s > 0.07:
            c.path([(3.35, mid), q], color=beam, width=0.5)
    words(c, 6.25, 1.05, "spots on a plate")
    c.path([(7.5, mid), (8.7, mid)], color="ink", width=1.2, arrow="->")
    words(c, 8.1, mid + 0.42, "by hand", "muted")
    x = 11.2
    p = sticks(c, x, mid, 6, (0, 2, 4), bondlength=1.0, colour=BRICK, width=1.5)
    far = corners(x, mid, 6, 1.62)
    for k, (a, b) in enumerate(zip(p, far, strict=True)):
        c.path([a, b], color="ink", width=1.1)
        words(c, *(b + np.array([0.0, 0.24 if k == 0 else -0.24]) if k in (0, 3) else b + np.array([0.42 if k < 3 else -0.42, 0.12 if k in (1, 5) else -0.12])),
              r"$\mathrm{CH_3}$" if k < 4 else r"$\mathrm{H_3C}$")
    words(c, x, 0.5, "a flat ring, six equal sides", BRICK)
