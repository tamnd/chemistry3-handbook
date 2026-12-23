"""A1, Chapter 10, fig:bee-three-views. Tea as you see it, as a photon meets it and as the chemist writes it."""

import random

from _a1_10 import ANALYTE, EDGE, STRUT, TEA, TITRANT, W, glass, page, seen, tint

from chb.figlib import FULL, figure

COLOURS = "real"
X0, X1, Y0, Y1, R = 4.95, 8.55, 1.55, 5.05, 0.14
WAYS = [Y0 + 0.4 + k * 0.54 for k in range(6)]


def crowd(seed, n=15):
    r, out = random.Random(seed), []
    while len(out) < n:
        p = (r.uniform(X0 + 0.25, X1 - 0.25), r.uniform(Y0 + 0.25, Y1 - 0.25))
        clear = all(abs(abs(p[1] - y) - R) > 0.05 for y in WAYS)             # no way may only graze a molecule
        if clear and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.5 ** 2 for q in out):
            out.append(p)
    return out


def stop(way, dots):
    """The x at which a photon on this way is caught, or None."""
    hit = [x for x, y in dots if abs(y - way) < R]
    return min(hit) if hit else None


DOTS = next(d for d in map(crowd, range(400)) if sum(stop(y, d) is None for y in WAYS) == 3 and min(s for y in WAYS if (s := stop(y, d))) > X0 + 0.9)


@figure("a1-10-three-views-tea", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Three pictures. Left, what you see: a glass of brown tea. Middle, what a photon meets: six arrows of light go into a field of brown dots, three end at a "
            "dot and three come out. Right, what the chemist writes: A equals epsilon c l.")
def views(c):
    page(c, FULL, 2.45)
    glass(c, 1.95, 1.65, 2.5, 3.3, 2.5, seen(TEA, 45))
    c.polygon([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], fill=tint(seen(TEA, 45), 0.75), color=EDGE, width=0.8)
    for x, y in DOTS:
        c.circle((x, y), R, fill="#7A4A12", color=None)
    for y in WAYS:
        s = stop(y, DOTS)
        c.arrow((X0 - 0.55, y), ((s - R) if s else X1 + 0.6, y), color="#C08A00", width=1.4)
    c.text((11.55, 3.75), r"$A = \varepsilon\, c\, l$", size="large")
    for y, words, colour in ((2.75, r"$c\, l$: how many in the way", TITRANT), (2.15, r"$\varepsilon$: how large each target", ANALYTE)):
        c.text((11.55, y), STRUT + words, color=colour)
    for x, words in ((1.95, "what you see"), (6.75, "what a photon meets"), (11.55, "what the chemist writes")):
        c.text((x, 0.65), STRUT + words, color="mutedtext")
