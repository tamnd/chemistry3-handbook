"""I1, Chapter 8, fig:sil-opening. A bubble of carbon dioxide and a grain of sand at one size, and what is inside each."""

import math
import random

from chb.figlib import FULL, figure
from chb.figlib import elements as el

from _i1_08 import page

COLOURS = "real"   # dark mode of the site keeps them

W, H = FULL, 2.75
GRAIN = [(-1.7, -0.6), (-1.35, 0.75), (-0.5, 1.6), (0.65, 1.7), (1.55, 0.95), (1.75, -0.2), (1.2, -1.35), (0.1, -1.75), (-1.1, -1.5)]


def molecule(c, x, y, turn, r=0.17):
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for q in (-1, 1):
        for d in (-0.045, 0.045):
            c.segment((x - d * v, y + d * u), (x + q * 0.5 * u - d * v, y + q * 0.5 * v + d * u), width=1.0, color="#6B7280")
    for q in (-1, 1):
        el.atom(c, (x + q * 0.5 * u, y + q * 0.5 * v), "O", r=r, show="mark")
    el.atom(c, (x, y), "C", r=r, show="none")


@figure("i1-08-opening-bubble-and-sand", size=(W, H), kind="drawing",
        alt="Left, a round bubble in blue water and, in a circle drawn from it, five separate molecules, each a dark ball between two red ones, "
            "with empty space around them. Right, a yellowish grain of the same size, and in its circle a net of large pale balls and red balls "
            "that fills the circle from edge to edge.")
def opening(c):
    page(c, W, H)
    c.rounded_rect(0.1, 0.75, 6.6, 6.85, 0.15, fill="#D8ECF7", color="muted", width=0.6)
    c.rounded_rect(6.85, 0.75, 13.35, 6.85, 0.15, fill="#F7F1E1", color="muted", width=0.6)
    x, y = 1.85, 2.55
    c.circle((x, y), 1.5, fill="#F4FAFD", color="#4B83A6", width=1.5)
    t = [math.radians(a) for a in range(115, 166, 5)]
    c.path([(x + 1.2 * math.cos(a), y + 1.2 * math.sin(a)) for a in t], color="white", width=4)
    c.path([(x + 1.2 * math.cos(a), y + 1.2 * math.sin(a)) for a in t], color="#9CC4DB", width=1.4)
    for bx, by, br in ((0.7, 5.9, 0.22), (1.5, 5.2, 0.13), (0.75, 4.65, 0.1), (2.3, 6.2, 0.16)):
        c.circle((bx, by), br, fill="#F4FAFD", color="#4B83A6", width=0.8)
    gx, gy = 8.6, 2.55
    k = 1.5 / 1.72
    pts = [(gx + k * u, gy + k * v) for u, v in GRAIN]
    c.polygon(pts, fill="#EAD9A8", color="#8A7336", width=1.3)
    for a, b, d, shade in ((2, 3, (0.35, 0.5), "#F6ECCB"), (6, 7, (0.2, -0.5), "#D6BF82")):
        p = (gx + k * d[0], gy + k * d[1])
        c.polygon([pts[a], pts[b], p], fill=shade, color="#8A7336", width=0.6)
    for a, d in ((1, (0.35, 0.5)), (4, (0.35, 0.5)), (5, (0.2, -0.5)), (8, (0.2, -0.5))):
        c.segment(pts[a], (gx + k * d[0], gy + k * d[1]), color="#8A7336", width=0.6)
    c.segment((gx + k * 0.35, gy + k * 0.5), (gx + k * 0.2, gy - k * 0.5), color="#8A7336", width=0.6)
    for x0, words in ((3.35, "a bubble"), (10.1, "a grain of sand")):
        c.text((x0, 0.38), words)
    # the two views from near by
    for (px, py), (cx, cy) in (((x + 0.45, y + 0.45), (4.65, 4.85)), ((gx + 0.45, gy + 0.45), (11.4, 4.85))):
        r = 1.75
        a0 = math.atan2(cy - py, cx - px)
        for q in (1, -1):
            c.segment((px + 0.1 * math.cos(a0 + q * 1.57), py + 0.1 * math.sin(a0 + q * 1.57)),
                      (cx + r * math.cos(a0 + q * 1.75), cy + r * math.sin(a0 + q * 1.75)), color="muted", width=0.6)
        c.circle((px, py), 0.1, color="ink", width=0.8)
        c.circle((cx, cy), r, fill="white", color="ink", width=1.0)
    for mx, my, turn in ((-0.75, 0.95, 20), (0.85, 0.75, 100), (0.1, 0.0, -35), (-0.95, -0.55, 75), (0.65, -0.95, 10)):
        molecule(c, 4.65 + mx, 4.85 + my, turn)
    # the net, drawn flat: silicon on a slightly shaken grid, oxygen on each bond, cut at the circle
    rng = random.Random(8)
    s, at = 0.72, {}
    for i in range(-3, 4):
        for j in range(-3, 4):
            at[i, j] = (11.4 + s * i + rng.uniform(-0.07, 0.07), 4.85 + s * j + rng.uniform(-0.07, 0.07))
    inside = lambda p, m: math.dist(p, (11.4, 4.85)) < m
    links = [(at[i, j], at[i + di, j + dj]) for i, j in at for di, dj in ((1, 0), (0, 1)) if (i + di, j + dj) in at]
    for p, q in links:
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        for e in (p, q):
            a, b = e, mid
            if not inside(a, 1.6) and not inside(b, 1.6):
                continue
            pts2 = [(a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])) for f in [n / 20 for n in range(21)]]
            pts2 = [u for u in pts2 if inside(u, 1.74)]
            if len(pts2) > 1:
                c.segment(pts2[0], pts2[-1], color="#6B7280", width=1.4)
    for p, q in links:
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if inside(mid, 1.62):
            el.atom(c, mid, "O", r=0.11, show="none")
    for p in at.values():
        if inside(p, 1.55):
            el.atom(c, p, "Si", r=0.2, show="none")
