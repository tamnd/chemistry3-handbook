"""P8, Chapter 9: the same soap with more and more salt."""

from _p8_09 import BACK, FULL, HEAD, OIL, bead, figure, math, page, panel, pool, random, smooth, tint, words, worm

W = 3.18


def walk(rnd, x0, y0, x1, y1, start, angle, steps, step=0.42, stiff=26):
    """A worm that turns by chance and stays in its field."""
    pts, a = [start], angle
    for _ in range(steps):
        for t in range(60):
            b = a + rnd.gauss(0, stiff + 3 * t)
            q = (pts[-1][0] + step * math.cos(math.radians(b)), pts[-1][1] + step * math.sin(math.radians(b)))
            if x0 < q[0] < x1 and y0 < q[1] < y1:
                break
        pts.append(q)
        a = b
    return smooth(pts, 6)


@figure("p8-09-worms-tangle", size=(FULL, 2.45), kind="particles",
        alt="Four fields with more and more salt. First separate balls. Then short rods. Then long worms that lie across one another like cooked "
            "noodles. Last, worms that are joined at places where three arms meet.")
def tangle(c):
    page(c, FULL, 2.45)
    rnd = random.Random(11)
    for k, (t, s) in enumerate((("balls", "no salt"), ("short rods", "some salt"), ("long worms", "more salt"), ("joints", "still more salt"))):
        x = 0.15 + 3.33 * k
        panel(c, x, 0.15, x + W, 6.05, t)
        words(c, x + W / 2, 0.55, s, colour="mutedtext")
        pool(c, x + 0.1, 0.95, x + W - 0.1, 5.45, skin=False, light=0.86)
        a, b, lo, hi = x + 0.3, x + W - 0.3, 1.15, 5.25
        if k == 0:
            for i in range(4):
                for j in range(6):
                    bead(c, (a + 0.25 + 0.68 * i + rnd.uniform(-0.17, 0.17), lo + 0.2 + 0.74 * j + rnd.uniform(-0.17, 0.17)), 0.12)
        elif k == 1:
            for i in range(3):
                for j in range(4):
                    m, d = (a + 0.4 + 0.88 * i + rnd.uniform(-0.1, 0.1), lo + 0.45 + 1.05 * j + rnd.uniform(-0.1, 0.1)), rnd.uniform(0, math.pi)
                    u, v = 0.22 * math.cos(d), 0.22 * math.sin(d)
                    worm(c, [(m[0] - u, m[1] - v), (m[0] + u, m[1] + v)], 0.24)
        elif k == 2:
            for q, d in (((a, 1.4), 20), ((a, 2.6), -10), ((a, 3.9), 15), ((a + 0.6, 5.2), -70), ((b, 5.0), 200), ((b, 2.0), 170)):
                worm(c, walk(rnd, a, lo, b, hi, q, d, 11), 0.22)
        else:
            net = {"A": (x + 0.55, 4.6), "B": (x + 1.65, 4.05), "C": (x + 2.6, 4.75), "D": (x + 0.95, 2.95), "E": (x + 2.35, 2.85), "F": (x + 1.6, 1.85),
                   "G": (x + 0.45, 1.6), "H": (x + 2.75, 1.45)}
            bow = 0.13
            lines = []
            for p, q in ("AB", "BC", "BD", "DF", "FE", "EC", "DA", "FG", "EH", "DG"):
                (x0, y0), (x1, y1) = net[p], net[q]
                m = ((x0 + x1) / 2 - bow * (y1 - y0), (y0 + y1) / 2 + bow * (x1 - x0))
                lines.append(smooth([net[p], m, net[q]], 8))
            for pts in lines:
                c.path(pts, color=HEAD, width=6.6, layer=BACK)
            for p in net.values():
                c.circle(p, 0.19, color=None, fill=HEAD, layer=BACK)
            for pts in lines:
                c.path(pts, color=tint(OIL, 0.35), width=3.4, layer=1)
            for p in net.values():
                c.circle(p, 0.13, color=None, fill=tint(OIL, 0.35), layer=1)
