"""A3, Chapter 12: a heap that is divided, spoons that count grains, and the mill."""

from _a3_12 import (
    ANALYTE,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    card,
    figure,
    math,
    model,
    np,
    page,
    power,
    spoon,
    tint,
    words,
)

LIGHT, DARK = "#E9DDC3", "#3F2A14"
SAND = "#D9C49A"


def quarter(c, x, y, r, k, fill, edge=INK, off=0.0):
    """The quarter k of a flat heap, moved outward by off."""
    a = np.linspace(k * math.pi / 2, (k + 1) * math.pi / 2, 30)
    m = (k + 0.5) * math.pi / 2
    x, y = x + off * math.cos(m), y + off * math.sin(m)
    c.polygon([(x, y), *[(x + r * math.cos(b), y + r * math.sin(b)) for b in a]], fill=fill, color=edge, width=1.0)
    return x, y


def grains(rng, x, y, r, n, small):
    """Places in a flat heap, small ones near the middle and large ones near the edge, turned by the golden angle."""
    for i in range(n):
        q, a = math.sqrt((i + 0.5) / n) * 0.93, (2.39996 * i + rng.normal(0, 0.06)) % (2 * math.pi)
        yield x + q * r * math.cos(a), y + q * r * math.sin(a), a, (0.05 if q < small else 0.1)


@figure("a3-12-quarter-the-heap", size=(FULL, 2.4), kind="drawing",
        alt="Three flat heaps from above. The first is cut like a cake into four quarters, with small grains in the middle and large ones at the edge. Two opposite quarters are kept and mixed. They make a new, smaller heap with small grains in the middle again, which is cut again. What is left is a quarter of the first heap.")
def heaps(c):
    page(c, FULL, 2.4)
    rng = np.random.default_rng(4)
    for x, r, n, said, mass in ((2.4, 1.85, 90, "cut", "25 kg"), (7.4, 1.31, 46, "mixed, cut again", "12.5 kg"), (11.7, 0.93, 24, "and so on", "6.25 kg")):
        y = 3.35
        for k in range(4):
            quarter(c, x, y, r, k, SAND if k % 2 == 0 else tint(GREY, 0.88), off=0.12)
        for u, v, a, s in grains(rng, x, y, r, n, 0.55):
            k = int(a // (math.pi / 2))
            m = (k + 0.5) * math.pi / 2
            if min(abs(u - x), abs(v - y)) > s:
                c.circle((u + 0.12 * math.cos(m), v + 0.12 * math.sin(m)), s, fill="#8A6A3B" if k % 2 == 0 else tint(GREY, 0.45), color=None)
        words(c, x, 0.95, mass)
        words(c, x, 0.45, said, "mutedtext")
    c.arrow((4.55, 3.35), (5.75, 3.35), color=INK, width=1.2)
    c.arrow((8.95, 3.35), (10.45, 3.35), color=INK, width=1.2)
    words(c, 6.7, 5.75, "brown: kept, grey: goes away", "mutedtext")


def disc(rng, x, y, r, n, dark, size):
    """n grains without overlap in a round spoon, and dark of them are dark."""
    places, k = [], 0
    while len(places) < n:
        k += 1
        assert k < 400000, "no room for the grains"
        q, a = math.sqrt(rng.uniform(0, 1)) * (r - size), rng.uniform(0, 2 * math.pi)
        p = (x + q * math.cos(a), y + q * math.sin(a))
        if all(math.hypot(p[0] - u, p[1] - v) > 1.9 * size for u, v in places):
            places.append(p)
    return [(p, j < dark) for j, p in enumerate(places)]


@figure("a3-12-three-spoons-three-answers", size=(FULL, 2.2), kind="particles",
        alt="Three round spoons, each with 200 small grains. The first has 1 dark grain, the second has 4, and the third has 2. Under them the answers: half a percent, 2 percent and 1 percent.")
def three(c):
    page(c, FULL, 2.2)
    model(c, 13.3, 5.25)
    draws = np.random.default_rng(172).binomial(200, 0.01, 3)
    assert list(draws) == [1, 4, 2], draws
    rng = np.random.default_rng(7)
    for k, d in enumerate(draws):
        x = 2.3 + 4.4 * k
        c.circle((x, 3.05), 1.75, fill="#F8FAFC", color=INK, width=1.3)
        for p, dark in disc(rng, x, 3.05, 1.7, 200, d, 0.072):
            c.circle(p, 0.09 if dark else 0.072, fill=DARK if dark else LIGHT, color=DARK if dark else "#A8926A", width=0.4)
        words(c, x, 0.85, f"{d} of 200")
        words(c, x, 0.38, f"answer: {d / 2:g} percent", ANALYTE)


@figure("a3-12-number-of-grains", size=(FULL, 2.7), kind="graph",
        alt="A falling straight line with powers of ten on both axes. Across: grains in the spoon from 100 to 10 million. Up: error in percent. Marked: 31 percent at 1,000 grains, 10 percent at 10,000 grains, and half a percent at 4 million grains.")
def scatter(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 1.25, 12.9, 6.1), (100, 1e7), (0.1, 100), logx=True, logy=True)
    p.axes([10.0**k for k in range(2, 8)], (0.1, 1, 10, 100), "grains in the spoon", "error of the spoon, percent", fy=lambda v: f"{v:g}", grid=True)
    n = np.logspace(2, 7, 40)
    p.points(n, [100 * spoon(0.01, v) for v in n], ANALYTE, 1.8)
    for v, said in ((1e3, "31 percent"), (1e4, "10 percent"), (4e6, "0.5 percent")):
        y = 100 * spoon(0.01, v)
        a, b = p.at(v, y)
        c.segment((a - 0.12, b), (a + 0.12, b), color=INK, width=1.4)
        c.segment((a, b - 0.12), (a, b + 0.12), color=INK, width=1.4)
        words(c, a + 0.2 if v < 1e6 else a, b + (0.25 if v < 1e6 else 0.45), said, pos="right" if v < 1e6 else "center")
    p.upright(4e6, y1=0.5)
    words(c, p.u(4e6) - 0.12, 1.55, "4 million", pos="left", size=FINE)


def sack(c, x0, y0, w, h, size, share, rng, spot, r, layered=False):
    """A window into a sack: grains on a net of six neighbours, a share of them dark, and the ring of one spoon."""
    step = 2.06 * size
    places = []
    j, y = 0, y0 + size + 0.02
    while y < y0 + h - size:
        x = x0 + size + 0.02 + (0.5 * step if j % 2 else 0)
        while x < x0 + w - size:
            places.append((x, y))
            x += step
        y += step * 0.866
        j += 1
    n = round(share * len(places))
    if layered:
        low = sorted(range(len(places)), key=lambda i: places[i][1] + rng.normal(0, 0.28))
        chosen = set(low[:n])
    else:
        chosen = set(rng.choice(len(places), n, replace=False).tolist())
    for i, p in enumerate(places):
        dark = i in chosen
        c.circle(p, size, n=24, fill=DARK if dark else LIGHT, color=None if size < 0.06 else ("#A8926A" if not dark else DARK), width=0.4)
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color=INK, width=1.1)
    c.circle(spot, r, color="white", width=4.2)
    c.circle(spot, r, color=DISTURB, width=2.0)
    inside = [i for i, p in enumerate(places) if math.hypot(p[0] - spot[0], p[1] - spot[1]) < r]
    return sum(i in chosen for i in inside), len(inside)


@figure("a3-12-sack-and-spoon", size=(FULL, 2.5), kind="particles",
        alt="Two windows into a sack with the same share of dark grains, 5 percent. Left the grains are large, and the ring of a spoon holds about 20 of them, none or one is dark. Right the grains are small and many, and the same ring holds hundreds, with dark ones spread evenly.")
def mill(c):
    page(c, FULL, 2.5)
    model(c, 13.3, 6.0)
    for x0, size, said, seed in ((0.4, 0.16, "coarse", 3), (7.1, 0.042, "ground", 8)):
        rng = np.random.default_rng(seed)
        d, n = sack(c, x0, 1.2, 5.9, 4.3, size, 0.05, rng, (x0 + 2.9, 3.3), 0.85)
        words(c, x0 + 2.95, 0.75, f"{said}: {n} grains in the ring,")
        words(c, x0 + 2.95, 0.28, f"{d} of them dark ({100 * d / n:.0f} percent)", ANALYTE)


@figure("a3-12-check-which-spoon", size=(FULL, 2.3), kind="particles",
        alt="Three windows into sacks with the same share of dark grains, each with the ring of the same spoon. A: large grains, well mixed. B: small grains, and nearly all of the dark ones lie at the bottom, below the ring. C: small grains, well mixed.")
def which(c):
    page(c, FULL, 2.3)
    model(c, 13.3, 5.5)
    for k, (name, size, layered, seed) in enumerate((("A", 0.16, False, 5), ("B", 0.05, True, 2), ("C", 0.05, False, 6))):
        x0 = 0.3 + 4.4 * k
        sack(c, x0, 0.95, 4.1, 4.1, size, 0.06, np.random.default_rng(seed), (x0 + 2.05, 3.5), 0.72, layered)
        words(c, x0 + 2.05, 0.45, name)
