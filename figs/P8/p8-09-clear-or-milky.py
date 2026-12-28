"""P8, Chapter 9: a milky and a clear glass with the same three things in them."""

from _p8_09 import EDGE, FULL, GREY, HEAD, OIL, WATER, figure, math, page, random, rect, tint, words

INK = "#57606B"


def places(n, r, far, seed):
    """n places in a circle that do not touch each other."""
    rnd, out = random.Random(seed), []
    while len(out) < n:
        a, d = rnd.uniform(0, 2 * math.pi), far * math.sqrt(rnd.random())
        p = (d * math.cos(a), d * math.sin(a))
        s = r * rnd.uniform(0.6, 1.4) if r > 0.2 else r
        if d + s < far and all(math.dist(p, q) > s + t + 0.05 for q, t in out):
            out.append((p, s))
    return out


@figure("p8-09-clear-or-milky", size=(FULL, 2.7), kind="drawing",
        alt="Two glasses in front of a striped card. Through the left one the stripes cannot be seen, it is white. A magnified circle shows large drops of oil of a "
            "micrometre. Through the right one the stripes are sharp. A circle that is magnified a hundred times more shows small "
            "equal drops of ten nanometres.")
def two(c):
    page(c, FULL, 2.7)
    for k in range(2):
        x = 0.35 + 6.75 * k
        for j in range(6):
            rect(c, x + 0.15, 1.45 + 0.75 * j, x + 2.8, 1.8 + 0.75 * j, None, 0, tint(GREY, 0.35))
        gx0, gx1 = x + 0.5, x + 2.5
        c.path([(gx0, 1.1), (gx1, 1.1), (gx1, 4.7), (gx0, 4.7)], closed=True, color=None, fill="#F2EFE4" if k == 0 else tint(WATER, 0.7), opacity=1.0 if k == 0 else 0.35)
        c.segment((gx0, 4.7), (gx1, 4.7), color=EDGE, width=1.2)
        c.path([(gx0, 6.0), (gx0, 1.1), (gx1, 1.1), (gx1, 6.0)], color=INK, width=1.8)
        o, r = (x + 4.65, 3.5), 1.55
        c.path([(x + 1.6, 3.0), (o[0] - 1.2, o[1] + 0.98)], color=INK, width=0.7)
        c.path([(x + 1.6, 2.8), (o[0] - 1.2, o[1] - 0.98)], color=INK, width=0.7)
        c.circle((x + 1.6, 2.9), 0.11, color=INK, width=1.0)
        c.circle(o, r, color=INK, width=1.4, fill=tint(WATER, 0.75))
        for p, s in places(9, 0.36, r - 0.06, 5) if k == 0 else places(30, 0.13, r - 0.08, 3):
            c.circle((o[0] + p[0], o[1] + p[1]), s, color=HEAD, width=1.2 if k == 0 else 1.6, fill=tint(OIL, 0.35))
        words(c, x + 1.5, 0.6, "milky" if k == 0 else "clear")
        words(c, o[0], 1.45, "drops of 1 µm and more" if k == 0 else "drops of 10 nm")
        words(c, o[0], 5.6, "magnified" if k == 0 else "100 times stronger", colour="mutedtext")
        words(c, o[0], 0.6, "shaken, and it will part" if k == 0 else "came by itself, and it stays")
