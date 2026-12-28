"""Figures of P9 Chapter 13, Section 2: the resist, its acid, and the scatter of few photons."""

from itertools import pairwise
from math import lgamma

from _p9_lgt import (
    BAD,
    CAT,
    ELECTRON,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    ION,
    VIOLET,
    Plot,
    bold,
    disc,
    figure,
    np,
    page,
    tint,
    wavy,
    words,
)


@figure("p9-13-mask-light-resist", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cross sections in a row. First a layer on a ground. Then a plate with gaps above it, light falls through the gaps, and the lit parts of the layer have another shade. Then the lit parts are gone. Last, the ground has grooves where the layer was open, and the layer is gone.")
def mask(c):
    """P9, Chapter 13, fig:lgt-mask. Four pictures of the idea, no steps."""
    page(c, FULL, 2.2)
    gaps = ((0.62, 1.12), (1.92, 2.42))
    for k, s in enumerate(("a layer", "light and shade", "one part has gone", "the pattern stays")):
        x = 0.1 + 3.4 * k
        words(c, x + 1.5, 0.45, s)
        if k == 3:
            pts = [(0, 1.0), (3.04, 1.0), (3.04, 2.0)]
            for a, b in reversed(gaps):
                pts += [(b, 2.0), (b, 1.55), (a, 1.55), (a, 2.0)]
            c.polygon([(x + u, v) for u, v in [*pts, (0, 2.0)]], fill=tint(ION, 0.55), color=ION, width=1.0, layer=FILL)
            continue
        c.polygon([(x, 1.0), (x + 3.04, 1.0), (x + 3.04, 2.0), (x, 2.0)], fill=tint(ION, 0.55), color=ION, width=1.0, layer=FILL)
        edges = [0, *[v for g in gaps for v in g], 3.04] if k else [0, 3.04]
        for i in range(len(edges) - 1):
            lit = i % 2
            if k == 2 and lit:
                continue
            c.polygon([(x + edges[i], 2.0), (x + edges[i + 1], 2.0), (x + edges[i + 1], 2.65), (x + edges[i], 2.65)], fill=tint(CAT, 0.75 if lit and k == 1 else 0.3),
                      color=CAT, width=0.8, layer=FILL)
            if k == 1 and not lit:
                c.polygon([(x + edges[i], 3.85), (x + edges[i + 1], 3.85), (x + edges[i + 1], 4.1), (x + edges[i], 4.1)], fill=INK, color=INK, width=0.6, layer=FILL)
        if k == 1:
            for a, b in gaps:
                for u in (a + 0.13, b - 0.13):
                    c.arrow((x + u, 5.1), (x + u, 2.75), color=VIOLET, width=1.4)
        if k == 0:
            words(c, x + 1.5, 2.32, "resist", color="white")
            words(c, x + 1.5, 1.5, "ground")


@figure("p9-13-acid-does-the-rest", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Left: a violet photon meets a molecule in the layer, and one acid is left, a small orange disc with H plus. Right: the acid wanders by five long chains with side groups. Behind it the groups are cut off, before it they are still there. A label says that it comes out of each cut unchanged.")
def acid(c):
    """P9, Chapter 13, fig:lgt-acid. The number of groups is a drawing."""
    page(c, FULL, 2.5)
    c.arrow((0.4, 5.3), (1.75, 3.75), color=VIOLET, width=2.2)
    words(c, 1.35, 5.2, "one photon", pos="right", color=VIOLET)
    c.polygon([(1.6, 2.7), (2.5, 2.7), (2.8, 3.25), (2.5, 3.8), (1.6, 3.8), (1.3, 3.25)], fill=tint(VIOLET, 0.75), color=VIOLET, width=1.2, layer=FILL)
    wavy(c, (2.95, 3.25), (4.0, 3.25), turns=3)
    disc(c, 4.4, 3.25, 0.32, CAT, "H$^+$", k=0.6)
    words(c, 2.2, 1.75, "one acid is born")
    path, cut = [(4.75, 3.4)], 0
    for i in range(5):
        x = 5.7 + 1.45 * i
        c.path([(x, 1.35 + 0.1 * j) for j in range(41)], color=INK, width=2.2)
        for j in range(3):
            y = 1.9 + 1.35 * j
            gone = i < 3 and j != (0, 2, 0)[i]
            cut += gone
            c.segment((x, y), (x + 0.32, y), color=GREY if gone else INK, width=1.1, dash="dashed" if gone else None)
            if not gone:
                disc(c, x + 0.52, y, 0.2, ELECTRON, "", k=0.55)
            else:
                path.append((x + 0.52, y))
    assert cut == 6
    order = [path[0], path[2], path[1], path[3], path[4], path[6], path[5]]
    for p, q in pairwise(order):
        c.arrow(p, q, color=CAT, width=1.1, dash="dotted")
    disc(c, *order[-1], 0.3, CAT, "H$^+$", k=0.6)
    words(c, 8.9, 5.85, "six cuts by one acid, and it goes on")
    words(c, 8.9, 0.6, "blue: groups that keep the chain from dissolving", color=ELECTRON)
    words(c, 2.2, 0.6, "dotted: its way", color=CAT)


@figure("p9-13-few-photons-rough-lines", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Three square fields with a dark vertical line on them. With 5 photons on each small square on average the line has holes and there are bites at its edges. With 20 photons only a few squares are wrong. With 80 photons the line is whole and its edges are straight.")
def rough(c):
    """P9, Chapter 13, fig:lgt-rough. Photons thrown by chance (seed 5). The light falls on the line itself, with a soft edge of one square; dark means at least half the mean."""
    page(c, FULL, 2.55)
    rng = np.random.default_rng(5)
    n, a = 20, 0.2
    share = np.array([1.0 if 6 <= i <= 13 else 0.3 if i in (5, 14) else 0.03 for i in range(n)])
    wrong = []
    for k, mean in enumerate((5, 20, 80)):
        x = 0.2 + 4.53 * k
        hits = rng.poisson(mean * share, size=(n, n))
        dark = hits >= mean / 2
        good = np.tile(share == 1.0, (n, 1))
        wrong.append(int((dark != good).sum()))
        for j in range(n):
            for i in range(n):
                if dark[j, i]:
                    c.polygon([(x + a * i, 1.3 + a * j), (x + a * (i + 1), 1.3 + a * j), (x + a * (i + 1), 1.3 + a * (j + 1)), (x + a * i, 1.3 + a * (j + 1))], fill=INK, color=None, layer=FILL)
        c.polygon([(x, 1.3), (x + a * n, 1.3), (x + a * n, 1.3 + a * n), (x, 1.3 + a * n)], fill=None, color=GREY, width=0.8)
        for i in (6, 14):
            c.segment((x + a * i, 1.3), (x + a * i, 1.3 + a * n), color=BAD, width=0.9, dash="dashed")
        words(c, x + a * n / 2, 5.8, bold(f"{mean} photons"))
        words(c, x + a * n / 2, 0.8, f"{wrong[-1]} squares of 400 wrong")
    assert wrong[0] > wrong[1] > wrong[2], wrong
    words(c, 6.73, 0.25, "each square: photons on average; red: the edges that were wanted", size=FINE)


def poisson(k, m):
    return np.exp(-m + k * np.log(m) - np.array([lgamma(v + 1) for v in k]))


@figure("p9-13-check-scatter", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph with photons on the spot from 0 to 110 and the share of the spots in percent. Three humps: A is narrow and high around 20, B is around 50, C is wide and low around 80.")
def scatter(c):
    """P9, Chapter 13, fig:lgt-check-scatter. The Poisson law with means 20, 50 and 80."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.5, 1.1, 13.0, 6.0), (0, 112), (0, 10))
    f.axes(xticks=range(0, 111, 10), yticks=(0, 2, 4, 6, 8, 10), xlabel="photons on the spot", ylabel="share of the spots, percent")
    tail = []
    for m, color, s in ((20, ELECTRON, "A"), (50, CAT, "B"), (80, INK, "C")):
        k = np.arange(0, 113)
        p = 100 * poisson(k, m)
        tail.append(p[k < m / 2].sum())
        keep = p > 0.01
        f.points(k[keep], p[keep], color=color, width=1.8)
        f.text(m, p.max() + 0.55, bold(s), color=color)
    assert tail[0] > tail[1] > tail[2]
