"""T2, Chapter 2, the pictures of the liquids that do not obey: four curves, long chains, and a crowd of grains."""

from _t2 import says
from _t2_02 import AMBER, BACK, BLUE, FULL, GREEN, GREY, ROSE, dot, graph, hatch, math, page, random, rect, tint, words

from chb.figlib import figure

CHAINS = (BLUE, AMBER, GREEN, ROSE, "#6D28D9")


@figure("t2-02-four-curves", size=(FULL, 2.9), kind="graph",
        alt="Shear stress against shear rate for four invented liquids. A is a straight line through zero. B starts steep and gets flat. C starts "
            "flat and gets steep. D is a straight line that starts above zero.")
def curves(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.4, 1.4, 9.8, 6.2), (0, 1), (0, 1), [], [], "shear rate", "shear stress")
    for f, col, end, name in ((lambda x: 0.55 * x, BLUE, 1, "A: water, syrup"), (lambda x: 0.72 * x**0.4, AMBER, 1, "B: thinner when fast"),
                              (lambda x: 0.95 * x**2.6, GREEN, 1, "C: thicker when fast"), (lambda x: 0.30 + 0.12 * x, ROSE, 1, "D: needs a push")):
        c.path([g((k / 80) ** 2 * end, f((k / 80) ** 2 * end)) for k in range(81)], color=col, width=2.0)
        words(c, 10.0, g(0, f(end))[1], name, pos="right", colour=col)
    dot(c, *g(0, 0.30), 0.1, ROSE)
    words(c, 1.25, g(0, 0.30)[1], r"$\tau_0$", pos="left", colour=ROSE)
    says(c, 13.2, 0.3, "invented")


def coil(rng, x, y, r, n=60):
    """A chain that lies as a coil around (x, y): a walk that is held near its middle."""
    out, a, px, py = [], rng.uniform(0, 6), 0.0, 0.0
    for _ in range(n):
        a += rng.gauss(0, 0.75)
        px, py = px + 0.16 * math.cos(a) - 0.05 * px / r, py + 0.16 * math.sin(a) - 0.05 * py / r
        d = math.hypot(px, py)
        if d > r:
            px, py = px * r / d, py * r / d
            a += 1.3
        out.append((x + px, y + py))
    return out


@figure("t2-02-long-chains-line-up", size=(FULL, 2.6), kind="particles",
        alt="Two gaps between plates. On the left, at rest, long chains lie as coils that hook into each other. On the right, in a fast flow, the "
            "same chains are drawn out and lie side by side along the flow.")
def chains(c):
    page(c, FULL, 2.6)
    rng = random.Random(12)
    for x, name in ((0.6, "at rest: a tangle"), (7.2, "in a fast flow: side by side")):
        rect(c, x, 1.6, x + 5.6, 4.8, colour=None, fill=GREY, k=0.95, width=0, layer=BACK)
        hatch(c, x, 1.3, x + 5.6, 1.6)
        hatch(c, x, 4.8, x + 5.6, 5.1)
        words(c, x + 2.8, 0.75, name)
    for k, (x, y) in enumerate(((1.75, 2.75), (2.9, 3.65), (3.45, 2.7), (4.5, 3.6), (5.05, 2.75))):
        c.path(coil(rng, x, y, 0.92), color=CHAINS[k], width=1.7, smooth=True)
    for k in range(5):
        y = 2.0 + 0.6 * k
        x0 = 7.5 + rng.uniform(0, 0.7)
        c.path([(x0 + 4.3 * j / 50, y + 0.13 * math.sin(1.7 * j / 5 + k) * math.cos(0.31 * j + 2 * k)) for j in range(51)], color=CHAINS[k], width=1.7, smooth=True)
    c.arrow((8.6, 5.55), (11.6, 5.55), color="ink", width=2.0)


@figure("t2-02-starch-crowd", size=(FULL, 2.6), kind="particles",
        alt="Two crowds of round grains in water under a plate. On the left the plate is pushed slowly, and there is water between the grains. On "
            "the right it is pushed fast, and chains of touching grains reach from plate to plate; they lean so that the moving plate presses them together.")
def starch(c):
    page(c, FULL, 2.6)
    r = 0.27
    for side, x in enumerate((0.6, 7.2)):
        rect(c, x, 1.6, x + 5.6, 4.9, colour=None, fill=BLUE, k=0.86, width=0, layer=BACK)
        hatch(c, x, 1.3, x + 5.6, 1.6)
        hatch(c, x, 4.9, x + 5.6, 5.2)
        rng = random.Random(4)
        chain = []
        if side:                                                       # two slanted chains of six grains that touch
            n, up = 6, (4.9 - 1.6 - 2 * r) / 5
            along = math.sqrt((2 * r) ** 2 - up**2) if up < 2 * r else 0.0
            n = 7 if up >= 2 * r else 6
            up = (4.9 - 1.6 - 2 * r) / (n - 1)
            along = math.sqrt(max((2 * r) ** 2 - up**2, 0))
            for s in (0.55, 3.0):
                chain += [(x + s + along * (n - 1 - k), 1.6 + r + up * k) for k in range(n)]   # they lean against the moving plate
        spots, tries = list(chain), 0
        room = 2 * r + (0.0 if side else 0.10)
        while tries < 6000 and len(spots) < 46:
            tries += 1
            p = (rng.uniform(x + r, x + 5.6 - r), rng.uniform(1.6 + r + 0.03, 4.9 - r - 0.03))
            if all(math.dist(p, q) > room + 0.02 for q in spots):
                spots.append(p)
        for p in spots:
            hot = p in chain
            c.circle(p, r, color=ROSE if hot else "#8F7A4A", width=1.4 if hot else 0.8, fill=tint(ROSE, 0.6) if hot else "#EDE3C4")
        words(c, x + 2.8, 0.75, ("pushed slowly: it flows", "pushed fast: it locks")[side])
    c.arrow((2.9, 5.6), (3.8, 5.6), color="ink", width=2.0)
    c.arrow((8.5, 5.6), (11.7, 5.6), color="ink", width=2.0)
