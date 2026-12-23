"""E1, Chapter 10, fig:glu-balls-come-together. Balls of polymer in water become a film, in four pictures."""

import math

from _e1_10 import CHAIN, FILL, OTHER, WATER, arc, area, box, clipped, coil, page, smooth, tangle, tint, words

from chb.figlib import FULL, figure

PALE = tint(CHAIN, 0.82)


@figure("e1-10-balls-come-together", size=(FULL, 2.35), kind="particles",
        alt="Four pictures. In the can: five round balls with a wound chain in each swim apart in water. 1, they come close: the balls touch, and water is in the gaps. "
            "2, they lose their round shape: the balls have become cells with six sides and no gap is left. 3, they become one: the borders are only faint dashed lines, and "
            "chains go across them.")
def balls(c):
    page(c, FULL, 2.35)
    w, y0, y1 = 3.1, 1.35, 4.75
    titles = (["in the can"], ["1. they", "come close"], ["2. they lose", "their round shape"], ["3. they", "become one"])
    r = 0.52
    for k in range(4):
        x0 = 0.1 + k * 3.36
        words(c, x0 + w / 2, 0.62, titles[k])
        box(c, x0, y0, x0 + w, y1, fill=tint(WATER, 0.82) if k < 2 else PALE, color=None)
        if k == 0:
            for j, p in enumerate(((0.65, 0.7), (2.35, 0.75), (1.5, 1.75), (0.7, 2.75), (2.5, 2.65))):
                q = (x0 + p[0], y0 + p[1])
                c.circle(q, r, color=CHAIN, width=1.0, fill=PALE, layer=FILL)
                tangle(c, q, r, seed=j, colour=CHAIN if j % 2 else OTHER)
        else:
            clip = (x0, y0, x0 + w, y1)
            rows = []
            for i in range(-1, 5):
                for j in range(-1, 5):
                    q = (x0 + 0.52 + 1.04 * (i + 0.5 * (j % 2)), y0 + 0.4 + 0.9 * j)
                    if clip[0] - 0.3 < q[0] < clip[2] + 0.3 and clip[1] - 0.3 < q[1] < clip[3] + 0.3:
                        rows.append((i, j, q))
            for i, j, q in rows:
                if k == 1:
                    ring = arc(q, r, r)
                else:
                    ring = [(q[0] + 0.6 * math.sin(math.radians(60 * a)), q[1] + 0.6 * math.cos(math.radians(60 * a))) for a in range(7)]
                ring = clipped(ring[:-1], *clip)
                if not ring:
                    continue
                area(c, ring, PALE, None)
                c.path(ring, closed=True, color=CHAIN, width=1.0 if k < 3 else 0.5, dash="solid" if k < 3 else "dashed", layer=FILL)
                size = r if k < 3 else 0.98
                if (k == 3 and (i + 2 * j) % 2) or not (clip[0] + 0.1 < q[0] < clip[2] - 0.1 and clip[1] < q[1] < clip[3]):
                    continue

                def ok(a, b, q=q, size=size):
                    return math.dist((a, b), q) < 0.86 * size and clip[0] + 0.05 < a < clip[2] - 0.05 and clip[1] + 0.05 < b < clip[3] - 0.05
                s = (min(max(q[0], clip[0] + 0.15), clip[2] - 0.15), min(max(q[1], clip[1] + 0.15), clip[3] - 0.15))
                pts = coil(ok, s, 26 if k < 3 else 40, 0.22, 10 * i + j + 50)
                c.path(smooth(pts), color=CHAIN if (i + j) % 2 else OTHER, width=0.9)
        box(c, x0, y0, x0 + w, y1, color="ink", width=0.9)
