"""E3, Chapter 2: grains of starch. Four plants on one scale, and one grain on its way from dry to paste."""

from _e3_02 import DOWN, FULL, GREY, INK, SUGAR, card, drop, figure, math, np, page, tint, words
from _e3_02_model import opened, width

PALE = tint(SUGAR, 0.72)


def grain(c, x, y, a, b, turned=0.0, rings=3, off=0.25, corners=0, seed=0, fill=PALE, line=1.0):
    """A grain with the half axes a and b. corners > 0 gives a polygon with round words of its own size, off moves the middle of the rings to one side."""
    g = np.random.default_rng(seed)
    n = corners or 48
    r = 1 + (g.uniform(-0.1, 0.1, n) if corners else np.zeros(n))
    w = math.radians(turned)
    for k in range(rings, 0, -1):
        s = k / rings
        pts = []
        for j in range(n):
            f = 2 * math.pi * j / n
            u, v = s * a * r[j] * math.cos(f) + off * a * (1 - s), s * b * r[j] * math.sin(f)
            pts.append((x + u * math.cos(w) - v * math.sin(w), y + u * math.sin(w) + v * math.cos(w)))
        c.polygon(pts, color=SUGAR, fill=fill if k == rings else None, width=line if k == rings else 0.5)


@figure("e3-02-grains-of-four-plants", size=(FULL, 2.6), kind="drawing",
        alt="Grains of starch from four plants on one scale. Potato: large ovals of 40 to 80 micrometres with rings. Wheat: discs of about 25 micrometres and small balls of about 5. "
            "Maize: grains with corners, about 15 micrometres. Rice: many very small grains with corners, about 5 micrometres.")
def four(c):
    page(c, FULL, 2.6)
    k = 0.031                                                                  # cm for one micrometre
    for j, (name, said) in enumerate((("potato", "up to 100 µm"), ("wheat", "12 to 35 and 2 to 10 µm"), ("maize", "10 to 20 µm"), ("rice", "0.1 to 7 µm"))):
        x = 0.05 + 3.36 * j
        card(c, x, 1.65, x + 3.24, 5.85, "light")
        words(c, x + 1.62, 6.22, name, color=SUGAR)
        words(c, x + 1.62, 1.25, said, color=GREY, size="footnotesize")
    for m, (x, y, a, b, w) in enumerate(((1.45, 4.75, 80, 56, 25), (2.4, 2.75, 48, 36, -20), (0.9, 2.65, 42, 31, 70), (2.8, 3.85, 22, 19, 0), (1.62, 3.55, 17, 15, 0), (0.45, 3.65, 20, 16, 20))):
        grain(c, x, y, k * a / 2, k * b / 2, w, 6 if a > 30 else 3, 0.45, seed=m)
    for m, (x, y, a, b) in enumerate(((4.2, 5.0, 28, 26), (5.75, 4.6, 32, 30), (4.3, 3.2, 25, 24), (5.8, 2.65, 30, 28), (5.0, 3.95, 7, 24), (4.6, 2.25, 22, 21), (6.05, 3.6, 20, 19))):
        grain(c, x, y, k * a / 2, k * b / 2, 20 * m, 3 if b > 10 else 1, 0.0, seed=m)
    for x, y, a in ((4.95, 5.4, 6), (3.75, 4.1, 5), (5.0, 2.35, 7), (6.35, 3.6, 5), (4.0, 2.2, 4), (5.1, 4.6, 5), (6.3, 5.4, 6), (4.95, 3.2, 4), (6.45, 2.0, 5)):
        grain(c, x, y, k * a / 2, k * a / 2, 0, 1)
    g = np.random.default_rng(4)
    for j in range(20):
        x, y = 7.3 + 0.8 * (j % 4) + g.uniform(-0.1, 0.1), 2.15 + 0.82 * (j // 4) + g.uniform(-0.15, 0.15)
        a = g.uniform(11, 19)
        grain(c, x, y, k * a / 2, k * a / 2, g.uniform(0, 60), 1, 0, 6, j)
    for j in range(108):
        x, y = 10.4 + 0.34 * (j % 9) + g.uniform(-0.09, 0.09), 1.9 + 0.33 * (j // 9) + g.uniform(-0.09, 0.09)
        a = g.uniform(3, 7)
        grain(c, x, y, k * a / 2, k * a / 2, g.uniform(0, 60), 1, 0, 5, j, line=0.7)
    c.segment((0.2, 0.55), (0.2 + 50 * k, 0.55), color=INK, width=2.4)
    words(c, 0.35 + 50 * k, 0.55, "50 µm, the same scale in all four fields", "right")


@figure("e3-02-grain-in-hot-water", size=(FULL, 2.15), kind="story",
        alt="One grain in water at five temperatures, from left to right. At 20 degrees small, with rings. At 60 degrees a little larger, part of the rings gone. At 70 degrees twice as wide, no rings, and short chains outside. "
            "At 95 degrees still wider and pale. The last picture shows torn pieces after stirring.")
def story(c):
    page(c, FULL, 2.15)
    mid = 3.25
    r0 = 0.36
    base = float(width([20.0])[0])
    for j, (t, a, b) in enumerate(((20, "20 °C", "in order"), (60, "60 °C", "order goes"), (70, "70 °C", "swells, chains leave"), (95, "95 °C", "at its widest"), (95, "stirred", "breaks"))):
        x = 1.15 + 2.62 * j + (0.1 if j > 2 else 0) + (0.25 if j == 4 else 0)
        r = r0 * float(width([t])[0]) / base
        lost = float(opened([t])[0])
        words(c, x, 0.95, a)
        words(c, x, 0.42, b, color=GREY, size="footnotesize")
        if j < 4:
            c.circle((x, mid), r, color=SUGAR, fill=tint(SUGAR, 0.6 + 0.3 * lost), width=1.2)
            for k in (0.33, 0.66):
                if lost < 0.2 or (lost < 0.5 and k > 0.5):
                    c.circle((x, mid), r * k, color=SUGAR, width=0.8, dash="solid" if lost < 0.2 else "dashed")
        if j >= 2:
            g = np.random.default_rng(j)
            for m in range(7 if j == 2 else 10):
                f = 2 * math.pi * (m + 0.3) / (7 if j == 2 else 10)
                q = r + 0.17
                px, py = x + q * math.cos(f), mid + q * math.sin(f)
                h = g.uniform(0, math.pi)
                c.path([(px + 0.22 * s * math.cos(h) - 0.05 * math.sin(7 * s) * math.sin(h), py + 0.22 * s * math.sin(h) + 0.05 * math.sin(7 * s) * math.cos(h)) for s in np.linspace(-1, 1, 13)],
                       color=DOWN, width=1.1)
        if j == 4:
            for m, (u, v, s) in enumerate(((-0.45, 0.35, 0.42), (0.4, 0.45, 0.36), (0.05, -0.35, 0.46), (0.65, -0.3, 0.26), (-0.6, -0.4, 0.27))):
                grain(c, x + u, mid + v, s, s * 0.7, 40 * m, 1, 0, 7, m, tint(SUGAR, 0.88))
        for f in (0.8, 2.2, 4.0, 5.4):
            q = 1.42
            if abs(q * math.cos(f)) < 1.15 or j != 4:
                drop(c, x + 0.86 * q * math.cos(f), mid - 0.05 + q * math.sin(f), 0.08)
        if j < 4:
            c.arrow((x + 1.1, 5.05), (x + 1.5, 5.05), color=INK, width=1.4)


