"""P4, Chapter 8, fig:pas-opening-map-of-a-pass. An invented map of mountains: two valleys, a ridge, its pass and the easiest way."""

from _p4_08 import FULL, INK, LAND, PASS, SMALL, WAY, FILL, math, np, page, pl, text, tint, walker

from chb.figlib import figure

H = 3.25
W = 2.54 * FULL


def high(x, y):
    """The height in metres at a place of the drawing (cm)."""
    m = x - 6.7 - 0.55 * math.sin(0.75 * y)                                 # how far it is from the ridge
    ridge = 1500 + 620 * math.exp(-((y - 7.7) / 2.1) ** 2) + 560 * math.exp(-((y - 0.4) / 1.9) ** 2) - 260 * math.exp(-((y - 4.1) / 1.6) ** 2)
    side = 90 * math.sin(1.1 * x + 0.6) * math.cos(0.9 * y) + 26 * ((y - 4.0) / 2.0) ** 2
    return 620 + ridge * math.exp(-(m / 2.55) ** 2) + side + (70 if x > 6.7 else 0) * (1 - math.exp(-(m / 2.0) ** 2))


def slope(p, d=0.02):
    return np.array([high(p[0] + d, p[1]) - high(p[0] - d, p[1]), high(p[0], p[1] + d) - high(p[0], p[1] - d)]) / (2 * d)


def the_pass():
    """The lowest place on the ridge: no slope, a top along the way and a bottom across it."""
    p = np.array([6.9, 4.2])
    for _ in range(60):
        d, g = 0.02, slope(p)
        m = np.array([(slope(p + (d, 0)) - slope(p - (d, 0))) / (2 * d), (slope(p + (0, d)) - slope(p - (0, d))) / (2 * d)])
        p = p - np.linalg.solve((m + m.T) / 2, g) * 0.7
    e = np.linalg.eigvalsh((m + m.T) / 2)
    assert e[0] < 0 < e[1]
    return p


def down(p, side, stop=0.35):
    out, q = [tuple(p)], np.array(p) + (0.08 * side, 0.0)
    while 0.9 < q[0] < W - 0.9:
        g = slope(q)
        if np.hypot(*g) < 25 * stop:
            break
        out.append(tuple(q))
        q = q - 0.05 * g / np.hypot(*g)
    return out


P = the_pass()
TOP = high(*P)


@figure("p4-08-opening-map-of-a-pass", size=(FULL, H), kind="drawing",
        alt="A map with brown lines of equal height. A ridge goes from the top to the bottom, with a high summit at each end. Between them lies the pass, the lowest "
            "place of the ridge. A thick green line goes from the left valley over the pass to the right valley.")
def opening(c):
    page(c, FULL, H)
    box = (0.05, W - 0.05, 0.05, 2.54 * H - 0.05)
    x0, x1, y0, y1 = box
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint("#4D7C0F", 0.93), layer=FILL)
    for v in range(600, 2300, 100):
        for q in pl.contour(high, box, v, n=110):
            c.path(q, color=LAND, width=1.0 if v % 500 == 0 else 0.45)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="muted", width=0.8)
    for v, start in ((1000, (4.3, 5.9)), (1000, (9.6, 5.6)), (1500, (5.6, 6.4)), (1500, (8.2, 1.3))):
        s = [q for q in pl.contour(high, box, v, n=110)]
        q = min((tuple(r) for u in s for r in u), key=lambda r: math.dist(r, start))
        c.text(q, str(v), pos="center", size=SMALL, color=LAND, halo=True)
    left, right = down(P, -1), down(P, 1)
    c.path(left[::-1] + right[1:], color=WAY, width=2.6, arrow="->")
    c.circle(tuple(P), 0.17, n=40, color=PASS, fill="white", width=1.8)
    c.text((P[0], P[1] + 0.33), "the pass", pos="above", color=PASS, halo=True, gap=2)
    text(c, 1.75, 6.9, "left valley", INK, halo=True)
    text(c, 11.8, 6.9, "right valley", INK, halo=True)
    for x, y, b in ((0.8, 1.2, False), (1.6, 2.3, True), (2.5, 1.0, False), (2.75, 4.1, True), (0.9, 4.9, False), (2.2, 5.4, False)):
        walker(c, x, y, 0.62, INK, back=b)
