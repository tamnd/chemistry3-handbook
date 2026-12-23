"""E1, Chapter 10, fig:glu-paint-in-three-views. The same dry wall as you see it, as balls that have grown together, and as the formula of one unit."""

import math

from _e1_10 import CHAIN, OTHER, bond2, box, coil, letter, page, polar, smooth, tint, words, zigzag

from chb.figlib import BACK, FILL, FULL, figure


@figure("e1-10-paint-in-three-views", size=(FULL, 2.5), kind="three-views",
        alt="Three pictures side by side. What you see: a wall with a fresh white field and a paint roller. What the balls do: cells with six sides and faint borders, chains that go "
            "across them, and white grains of pigment between. What the chemist writes: a chain of carbon in square brackets with an open bond at each end, and on it a group with "
            "two oxygen atoms and the letter R.")
def views(c):
    page(c, FULL, 2.5)
    w, y0, y1 = 4.2, 1.15, 5.55
    for k, t in enumerate(("what you see", "what the balls do", "what the chemist writes")):
        words(c, 0.1 + w / 2 + 4.5 * k, 0.55, t)
    x = 0.1
    box(c, x, y0, x + w, y1, fill="#D6C7A8", color=None, layer=BACK)
    c.path([(x, y1), (x + 3.0, y1), (x + 3.0, y0 + 2.3), (x + 2.1, y0 + 2.3), (x + 2.1, y0 + 1.5), (x + 1.05, y0 + 1.5), (x + 1.05, y0 + 1.0), (x, y0 + 1.0)], closed=True,
           color=None, fill="white", layer=BACK)
    c.rounded_rect(x + 2.0, y0 + 1.95, x + 3.4, y0 + 2.45, 0.14, color="ink", width=1.0, fill="#F5F5F4", layer=FILL)
    c.path([(x + 3.4, y0 + 2.2), (x + 3.75, y0 + 2.2), (x + 3.75, y0 + 1.5), (x + 2.8, y0 + 1.5), (x + 2.8, y0 + 1.15)], color="ink", width=1.6)
    c.rounded_rect(x + 2.66, y0 + 0.2, x + 2.94, y0 + 1.15, 0.1, color="ink", width=0.9, fill="#B45309", layer=FILL)
    box(c, x, y0, x + w, y1, width=0.9)
    x = 4.6
    box(c, x, y0, x + w, y1, fill=tint(CHAIN, 0.85), color=None, layer=BACK)
    clip = (x, y0, x + w, y1)
    for i in range(-1, 5):
        for j in range(-1, 5):
            q = (x + 0.6 + 1.3 * (i + 0.5 * (j % 2)), y0 + 0.5 + 1.126 * j)
            if not (clip[0] - 0.7 < q[0] < clip[2] + 0.7 and clip[1] - 0.7 < q[1] < clip[3] + 0.7):
                continue
            ring = [(q[0] + 0.75 * math.sin(math.radians(60 * a)), q[1] + 0.75 * math.cos(math.radians(60 * a))) for a in range(7)]
            for a, b in zip(ring, ring[1:]):
                if all(clip[0] <= p[0] <= clip[2] and clip[1] <= p[1] <= clip[3] for p in (a, b)):
                    c.segment(a, b, color=CHAIN, width=0.5, dash="dashed")
            if (i + j) % 2 == 0 and clip[0] < q[0] < clip[2] and clip[1] < q[1] < clip[3]:
                s = (min(max(q[0], clip[0] + 0.2), clip[2] - 0.2), min(max(q[1], clip[1] + 0.2), clip[3] - 0.2))

                def ok(a, b, q=q):
                    return math.dist((a, b), q) < 1.0 and clip[0] + 0.06 < a < clip[2] - 0.06 and clip[1] + 0.06 < b < clip[3] - 0.06
                c.path(smooth(coil(ok, s, 38, 0.25, 7 * i + j + 60)), color=CHAIN if i % 2 else OTHER, width=0.9)
    for p in ((0.75, 1.1), (2.6, 0.7), (3.5, 2.0), (1.6, 2.5), (0.7, 3.6), (3.0, 3.6)):
        q = (x + p[0], y0 + p[1])
        c.path([polar(q, 50 * a + 12, 0.2 + 0.04 * (a % 2)) for a in range(7)], closed=True, color="ink", width=0.7, fill="white")
    box(c, x, y0, x + w, y1, width=0.9)
    x = 9.1
    box(c, x, y0, x + w, y1, fill="white", width=0.9)
    z = zigzag((x + 0.55, y0 + 2.85), 4, 0.8)
    c.path(z, color="ink", width=1.3)
    a = z[2]
    b = (a[0], a[1] - 0.85)
    c.segment(a, b, color="ink", width=1.3)
    o = polar(b, 210, 0.8)
    n = polar(b, -30, 0.8)
    c.segment(b, o, color="ink", width=1.3)
    bond2(c, b, o, off=0.1, side=1, short=0.06, width=1.3)
    c.segment(b, n, color="ink", width=1.3)
    r = polar(n, 30, 0.75)
    c.segment(n, r, color="ink", width=1.3)
    letter(c, o, r"\mathrm{O}", 0.2, color="#B91C1C")
    letter(c, n, r"\mathrm{O}", 0.2, color="#B91C1C")
    letter(c, r, r"\mathrm{R}", 0.2)
    for q, s in ((x + 0.9, 1), (x + 2.35, -1)):
        q += 0.02
        c.path([(q + 0.14 * s, y0 + 3.75), (q, y0 + 3.75), (q, y0 + 2.45), (q + 0.14 * s, y0 + 2.45)], color="ink", width=1.2)
    words(c, x + 2.5, y0 + 2.4, "n", pos="right", gap=0, size="footnotesize")
    words(c, x + w / 2, y0 + 0.45, "R: a small group", size="footnotesize")
