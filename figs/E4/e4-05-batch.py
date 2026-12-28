"""E4, Chapter 5, Section 5.3: one batch of melt and its trace, enrichment against the melted share, melt and residue, drops that leave, and the check on three curves."""

import math

# names
from _e4_ppm import (BACK, FILL, FULL, GREY, MAIN, MELT, OLIV, ONE, SEVEN, START, THREE, TWO, W, arrow, batch, bulk, curve, figure, kept, mark, page, panel, pattern, plot, rect, rich, says,
                     tint, trail, words)
# end

DOT = "#BE123C"


def scatter(n, x0, y0, x1, y1, seed):
    """n places in a box, on a grid that is shaken a little with a fixed seed."""
    w, h = x1 - x0, y1 - y0
    cols = max(1, round(math.sqrt(n * w / h)))
    rows = math.ceil(n / cols)
    out, v = [], seed
    for k in range(n):
        i, j = k % cols, k // cols
        v = (v * 7919 + 104729) % 1000003
        a = (v % 1000) / 1000 - 0.5
        v = (v * 7919 + 104729) % 1000003
        b = (v % 1000) / 1000 - 0.5
        out.append((x0 + w * (i + 0.5 + 0.55 * a) / cols, y0 + h * (j + 0.5 + 0.55 * b) / rows))
    return out


@figure("e4-05-one-element-one-batch", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A square of rock before and after melting. Before, 200 red dots are spread evenly. After, a tenth of the square is melt at the top and holds 105 dots, and the crystals below hold 95. The melt is 5.3 times as rich as the rock.")
def one(c):
    page(c, FULL, 2.8)
    F, D, n = 0.10, 0.10, 200
    inside = round(n * F * rich(F, D))
    assert inside == 105
    s, y0 = 4.6, 1.35
    rect(c, 0.5, y0, 0.5 + s, y0 + s, colour="ink", width=1.2, fill=tint(OLIV, 0.75), layer=BACK)
    for x, y in scatter(n, 0.55, y0 + 0.05, 0.45 + s, y0 + s - 0.05, 5):
        c.circle((x, y), 0.055, fill=DOT, color=None, width=0, layer=MAIN)
    words(c, 0.5 + s / 2, y0 + s + 0.4, "before: 200 atoms in the rock")
    arrow(c, 5.35, y0 + s / 2, 6.35, y0 + s / 2)
    x0 = 6.6
    top = s * F
    rect(c, x0, y0, x0 + s, y0 + s, colour="ink", width=1.2, fill=tint(OLIV, 0.75), layer=BACK)
    rect(c, x0, y0 + s - top, x0 + s, y0 + s, colour=MELT, width=1.0, fill=tint(MELT, 0.6), layer=FILL)
    for x, y in scatter(inside, x0 + 0.05, y0 + s - top + 0.04, x0 + s - 0.05, y0 + s - 0.04, 9) + scatter(n - inside, x0 + 0.05, y0 + 0.05, x0 + s - 0.05, y0 + s - top - 0.05, 7):
        c.circle((x, y), 0.055, fill=DOT, color=None, width=0, layer=MAIN)
    words(c, x0 + s / 2, y0 + s + 0.4, "after: a tenth is melt")
    words(c, x0 + s + 0.12, y0 + s - top / 2, ["105 in", "the melt"], pos="right", colour=MELT)
    words(c, x0 + s + 0.12, y0 + s / 2 - 0.3, ["95 in the", "crystals"], pos="right", colour=OLIV)
    words(c, x0 + s / 2, 0.85, "the melt is 5.3 times as rich as the rock")
    says(c, W - 0.2, 0.35, r"computed with $D = 0.1$")


@figure("e4-05-enrichment-against-share", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="How many times richer than the rock a batch is, on a scale of powers of ten, against the melted share from 0 to 100 percent. The line for D = 0.01 starts at 100 and falls. The line for D = 0.1 starts at 10. The line for D = 1 is flat at 1. The line for D = 10 starts at 0.1 and rises. At the right end all lines meet at 1.")
def enrich(c):
    page(c, FULL, 2.8)
    x0, y0, x1, y1 = 1.5, 1.35, 12.2, 6.0

    def at(u, v):
        return x0 + (x1 - x0) * u / 100, y0 + (y1 - y0) * (math.log10(v) + 1) / 3

    for v in (0.1, 1, 10, 100):
        c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="light", width=0.8, layer=BACK)
        words(c, x0 - 0.1, at(0, v)[1], f"{v:g}", pos="left", gap=1.5)
    for u in (0, 20, 40, 60, 80, 100):
        c.segment((at(u, 1)[0], y0 - 0.08), (at(u, 1)[0], y0), width=0.8)
        words(c, at(u, 1)[0], y0 - 0.32, str(u))
    c.path([(x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.3, y1 + 0.6, "times richer than the rock", pos="right", colour="mutedtext")
    words(c, (x0 + x1) / 2, 0.55, "melted share in percent", colour="mutedtext")
    for D, colour, u, v in ((0.01, ONE, 4.5, 30), (0.1, TWO, 5, 3.3), (1, GREY, 50, 0.72), (10, THREE, 50, 0.29)):
        curve(c, at, lambda u: rich(u / 100, D), 0, 100, colour=colour, width=2.2, n=400)
        words(c, *at(u, v), f"$D = {D:g}$", pos="right", colour=colour)
        mark(c, *at(0, 1 / D), colour)
    says(c, W - 0.2, 0.55, "computed")


@figure("e4-05-what-the-crystals-keep", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A pattern of seven rare earths. The rock is a flat line at 2.7. The melt lies above it and falls from 30 for cerium to 13 for lutetium. The crystals lie below it and rise from 0.64 for cerium to 1.9 for lutetium.")
def keeps(c):
    page(c, FULL, 2.8)
    at = pattern(c, (1.3, 1.3, 9.4, 6.1), (0.4, 60), (0.5, 1, 2, 5, 10, 20, 50))
    melt = {e: batch(0.07, e) for e in SEVEN}
    rest = {e: kept(0.07, e) for e in SEVEN}
    for e in SEVEN:
        assert abs(0.07 * melt[e] + 0.93 * rest[e] - START) < 1e-9
    trail(c, at, melt, MELT, sign=mark, width=2.2)
    trail(c, at, {e: START for e in SEVEN}, "ink", width=1.4, dash="dashed")
    trail(c, at, rest, OLIV, sign=mark, width=2.2)
    words(c, 9.6, at("Lu", melt["Lu"])[1], ["the melt,", r"7\,\% of the rock"], pos="right", colour=MELT)
    words(c, 9.6, at("Lu", START)[1] + 0.2, "the rock before", pos="right")
    words(c, 9.6, at("Lu", rest["Lu"])[1] - 0.35, ["the crystals", "that stay"], pos="right", colour=OLIV)
    says(c, W - 0.2, 0.35, "model")


@figure("e4-05-drop-by-drop", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left: a rock with melt between its grains, and one thick arrow upwards, marked one batch, 3.6 times as rich. Right: the same rock with three thin arrows upwards one after the other. The first drop is 10 times as rich, after 10 percent 3.9 times, after 20 percent 1.3 times.")
def drops(c):
    page(c, FULL, 2.7)
    D = 0.1

    def now(F):
        return (1 - F) ** (1 / D - 1) / D

    assert abs(rich(0.2, D) - 3.6) < 0.05 and abs(now(0.1) - 3.87) < 0.01 and abs(now(0.2) - 1.34) < 0.01
    panel(c, 0.2, 0.75, 4.9, 6.6, "one batch")
    rect(c, 0.9, 1.1, 4.2, 3.0, colour=OLIV, width=1.2, fill=tint(OLIV, 0.7), layer=FILL)
    arrow(c, 2.55, 3.1, 2.55, 4.4, colour=MELT, width=9)
    words(c, 2.55, 5.25, [r"20\,\% go at once,", "3.6 times as rich"], line=0.45)
    words(c, 2.55, 2.05, ["the melt waited", "with its crystals"], line=0.45)
    panel(c, 5.1, 0.75, W - 0.2, 6.6, "drop by drop")
    x0 = 5.5
    for k, (F, name) in enumerate(((0, "first drop"), (0.1, r"after 10\,\%"), (0.2, r"after 20\,\%"))):
        x = x0 + 2.55 * k
        v = max(0.05, (1 - F) ** (1 / D - 1))
        rect(c, x, 1.1, x + 2.1, 3.0, colour=OLIV, width=1.2, fill=tint(OLIV, 0.92 - 0.35 * v), layer=FILL)
        for px, py in scatter(round(40 * v), x + 0.08, 1.15, x + 2.02, 2.95, 3 + k):
            c.circle((px, py), 0.05, fill=DOT, color=None, width=0, layer=MAIN)
        arrow(c, x + 1.05, 3.1, x + 1.05, 4.0, colour=MELT, width=2.5)
        c.circle((x + 1.05, 4.35), 0.24, fill=tint(MELT, 0.4), color=MELT, width=1.0, layer=MAIN)
        words(c, x + 1.05, 5.35, [name, f"{now(F):.2g} times"], line=0.45)
    says(c, W - 0.2, 0.35, "computed, times richer than the rock")


@figure("e4-05-first-drop-last-drop", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three lines against the melted share from 0 to 40 percent, for D = 0.1, all starting at 10 times. The drop that leaves now falls fastest and is near zero at 30 percent. All drops together and the batch fall slowly side by side, to 2.5 and 2.2 at 40 percent.")
def three(c):
    page(c, FULL, 2.7)
    D = 0.1
    at = plot(c, (1.2, 1.3, 9.0, 5.8), (0, 40), (0, 10), (0, 10, 20, 30, 40), (0, 2, 4, 6, 8, 10), "melted share in percent", "times richer than the rock", grid=True)
    batch_line = lambda u: rich(u / 100, D)                                              # noqa: E731
    now = lambda u: (1 - u / 100) ** (1 / D - 1) / D                                      # noqa: E731
    all_of = lambda u: (1 - (1 - u / 100) ** (1 / D)) / (u / 100) if u else 1 / D         # noqa: E731
    total = sum(now(100 * (k + 0.5) / 40000 * 0.4) for k in range(40000)) / 40000
    assert abs(total - all_of(40)) < 1e-6
    for f, colour, name, u, v in ((all_of, TWO, "all drops together", 13.5, 7.0), (batch_line, ONE, "one batch", 26, 4.2), (now, THREE, "the drop that leaves now", 22.5, 1.35)):
        curve(c, at, f, 0, 40, colour=colour, width=2.2)
        words(c, *at(u, v), name, pos="right", colour=colour)
    says(c, W - 0.2, 0.5, r"computed with $D = 0.1$")


@figure("e4-05-check-which-curve", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three lines against the melted share from 0 to 30 percent, on a scale of powers of ten. A starts near 8 and falls to 2.6. B is nearly flat just below 1. C starts above 100 and falls steeply to 3.3.")
def which(c):
    page(c, FULL, 2.5)
    x0, y0, x1, y1 = 1.5, 1.3, 11.2, 5.4

    def at(u, v):
        return x0 + (x1 - x0) * u / 30, y0 + (y1 - y0) * (math.log10(v) + 0.5) / 2.7

    for v in (1, 10, 100):
        c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="light", width=0.8, layer=BACK)
        words(c, x0 - 0.1, at(0, v)[1], f"{v:g}", pos="left", gap=1.5)
    for u in (0, 10, 20, 30):
        c.segment((at(u, 1)[0], y0 - 0.08), (at(u, 1)[0], y0), width=0.8)
        words(c, at(u, 1)[0], y0 - 0.32, str(u))
    c.path([(x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.3, y1 + 0.6, "times richer than the rock", pos="right", colour="mutedtext")
    words(c, (x0 + x1) / 2, 0.55, "melted share in percent", colour="mutedtext")
    for D, name, u, dy in ((bulk("Yb"), "A", 1.2, -0.3), (1.135, "B", 3, 0.28), (0.009, "C", 1.8, 0.32)):
        curve(c, at, lambda s: rich(s / 100, D), 0, 30, colour="ink", width=2.0, n=300)
        words(c, at(u, 1)[0], at(u, rich(u / 100, D))[1] + dy, f"${name}$")
    says(c, W - 0.2, 0.55, "computed")
