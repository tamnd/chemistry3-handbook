"""M2, Chapter 6, Section 6.2: the order of a sum, layers, a sum that dies fast, and the idea of Ewald."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_06 import GOLD, MARK, MINUS, PLUS, WRONG, benson, cubes, field, ion, page, plot
from chb.figlib import FULL, WIDE, figure, tint


@figure("m2-06-order-of-a-sum", size=(FULL, 2.5), kind="graph",
        alt="The same terms one, minus one half, plus one third and so on, added in two orders. One plus and one minus in turn go to 0.693. "
            "One plus and two minus in turn go to 0.347.")
def order(c):
    page(c, FULL, 2.5)
    f = plot(c, (0, 30), (0, 1), (0.8, 0.95, 8.4, 5.4))
    f.axes("", "", xticks=range(0, 31, 5), yticks=(0, 0.25, 0.5, 0.75, 1.0), over=0.15)
    c.text((0.8, 5.95), "sum so far", pos="center")
    c.text((4.6, 0.1), "terms added", pos="center")
    a = [(-1) ** k / (k + 1) for k in range(30)]
    b, up, down = [], 1, 2
    while len(b) < 30:
        b += [1 / up, -1 / down, -1 / (down + 2)]
        up += 2
        down += 4
    for row, end, color, y, rule in ((a, math.log(2), MINUS, 0.72, r"1-\frac12+\frac13-\frac14+\cdots"), (b, math.log(2) / 2, WRONG, 0.33, r"1-\frac12-\frac14+\frac13-\frac16-\cdots")):
        s = np.cumsum(row)
        f.curve((list(range(1, 31)), s), color=color, width=0.8)
        for n, v in enumerate(s, 1):
            c.point(f(n, v), color=color, r=1.4)
        c.segment(f(0, end), f(30.4, end), color=color, width=0.8, dash="dashed")
        c.text(f(30.5, end), f"{end:.3f}", pos="right", gap=3, color=color)
        c.label((10.1, f(0, y)[1] - 0.62), rule, pos="right", gap=0, color=color, size="footnotesize")


@figure("m2-06-layers-pull-weakly", size=(FULL, 2.55), kind="drawing",
        alt="Five layers of salt seen from the side, with one marked ion in the middle one. The own layer gives 1.6155, the two next ones "
            "together 0.1336, the two after them minus 0.0016. The sum is 1.7475.")
def layers(c):
    page(c, FULL, 2.55)
    rows = {0: "1.6155", 1: "0.0668", 2: "-0.0008"}
    for k in range(-2, 3):
        y = 3.4 + 1.12 * k
        c.rounded_rect(0.1, y - 0.5, 7.0, y + 0.5, 0.1, fill=tint(GOLD, 0.75 if k == 0 else 0.93), color="muted", width=0.5)
        for i in range(-3, 4):
            ion(c, (3.55 + 0.95 * i, y), (i + k) % 2 == 0, 0.4)
        wide = {0: 1.6155, 1: 0.0668, 2: 0.0008}[abs(k)]
        c.polygon([(7.5, y - 0.25), (7.5 + max(2.2 * wide, 0.02), y - 0.25), (7.5 + max(2.2 * wide, 0.02), y + 0.25), (7.5, y + 0.25)], fill=tint(MARK, 0.6), color=MARK, width=0.7)
        c.label((7.6 + 2.2 * wide, y), rows[abs(k)], pos="right", gap=3)
        if k == 0:
            c.text((12.95, y), "92\\%", pos="center", color=MARK)
    c.circle((3.55, 3.4), 0.42, color="ink", width=1.4)
    c.text((7.5, 0.25), "each layer's part of the constant", pos="right", gap=0, color="mutedtext")


@figure("m2-06-field-over-a-layer", size=(FULL, 2.6), kind="graph",
        alt="Left: a layer of salt from the side and a small plus charge over a minus ion, at the height h. Right: the strength of the pull against the "
            "height. At half a step it is 0.65, at one step 0.067, at two steps less than 0.001.")
def over(c):
    page(c, FULL, 2.6)
    for i in range(6):
        ion(c, (0.7 + 0.95 * i, 2.6), i % 2 == 1, 0.42)
    x = 0.7 + 0.95 * 2
    c.arrow((x, 5.0), (x, 4.3), color=WRONG, width=1.2)
    ion(c, (x, 5.0), True, 0.42)
    c.segment((x + 0.4, 5.0), (6.1, 5.0), color="muted", width=0.5, dash="dashed")
    c.arrow((5.9, 2.6), (5.9, 5.0), both=True, width=0.7)
    c.label((5.9, 3.8), "h", pos="right", gap=3)
    c.text((3.1, 1.5), "one flat layer of salt", pos="center", color="mutedtext")
    f = plot(c, (0, 2.5), (0, 1.0), (7.7, 0.95, 12.3, 5.4))
    f.axes(r"h/r_0", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.15)
    c.text((7.7, 5.85), "pull, in units of the pull of a pair", pos="center")
    f.curve(lambda h: field(0, 0, h), 0.4, 2.5, color=MARK)
    f.curve(lambda h: 1 / h, 1.0, 2.5, color="muted", width=0.9, dash="dashed")
    c.text(f(1.3, 1 / 1.3), "one ion by itself", pos="above right", gap=1, color="mutedtext")
    for h in (0.5, 1.0, 2.0):
        c.point(f(h, field(0, 0, h)), color=MARK, r=2.4)
    c.text(f(0.5, field(0, 0, 0.5)), "0.65", pos="right", gap=4, size="footnotesize")
    c.text(f(1.0, field(0, 0, 1.0)), "0.067", pos="above right", gap=3, size="footnotesize")


@figure("m2-06-three-terms", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The error of the sum against the number of different terms, on a log scale. Neutral cubes fall slowly, from 0.3 with 3 terms to "
            "about one in a hundred thousand with 160 terms. The fast sum falls to four in a hundred thousand with three terms and to one in ten million with five.")
def fast(c):
    f = plot(c, (0, 2.5), (-7, 0), (0, 0, 8.6, 5.2))
    ticks = (1, 3, 10, 30, 100, 300)
    f.axes("", "", xticks=[math.log10(t) for t in ticks], xticklabels=[str(t) for t in ticks], yticks=range(-7, 1), yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-7, 1)], over=0.15)
    c.text((0, 5.75), "error of the sum", pos="center")
    c.text((4.3, -1.0), "different terms that you add", pos="center")
    xs, ys = [], []
    for n in range(1, 11):
        xs.append(math.log10((n + 1) * (n + 2) * (n + 3) // 6 - 1))
        ys.append(math.log10(abs(cubes(n) - 1.7475645946)))
    f.curve((xs, ys), color=MINUS, width=0.9)
    for p in zip(xs, ys, strict=True):
        c.point(f(*p), color=MINUS, r=2.4)
    c.text(f(xs[4], ys[4]), "neutral cubes", pos="above right", gap=8, color=MINUS)
    total, xs, ys = 0.0, [], []
    for n, (_s, v) in enumerate(benson(34), 1):
        total += v
        xs.append(math.log10(n))
        ys.append(math.log10(abs(total - 1.7475645946)))
    f.curve((xs, ys), color=WRONG, width=0.9)
    for p in zip(xs, ys, strict=True):
        c.point(f(*p), color=WRONG, r=2.4)
    c.text(f(xs[2], ys[2]), "the fast sum", pos="right", gap=8, color=WRONG)


@figure("m2-06-ewald-in-pictures", size=(FULL, 2.6), kind="drawing",
        alt="Three rows. First, sharp charges up and down in turn. Second, the same sharp charges, each with a cloud of the other sign around "
            "it. Third, only soft clouds, which add to a smooth wave. The first row is the second one plus the third one.")
def ewald(c):
    page(c, FULL, 2.6)
    x0, step, n = 0.8, 1.55, 6
    xs = np.linspace(0.025, 9.325, 400)
    wave = sum((-1) ** k * np.exp(-(((xs - x0 - step * k) / 0.62) ** 2)) for k in range(-3, 10))
    for y, words, under in ((5.35, "points", "a slow sum"), (3.3, "= points in clouds", "short reach"), (1.15, "+ soft clouds", "one smooth wave")):
        c.segment((0.025, y), (9.325, y), color="muted", width=0.5)
        if y < 5:
            sign = -1 if y > 2 else 1
            c.path([(0.025, y), *zip(xs, y + sign * 0.55 * wave, strict=True), (9.325, y)], color=MARK, width=0.9, fill=tint(MARK, 0.8), closed=True)
        if y > 2:
            for k in range(n + 1):
                x = x0 + step * k
                if x < 9.3:
                    plus = k % 2 == 0
                    c.arrow((x, y), (x, y + (0.85 if plus else -0.85)), color=PLUS if plus else MINUS, width=1.6)
        c.text((9.85, y + 0.25), words, pos="right", gap=0)
        c.text((9.85, y - 0.3), under, pos="right", gap=0, color="mutedtext")


@figure("m2-06-check-add-two-terms", size=(WIDE, 1.9), aspect="auto", kind="drawing",
        alt="A table with the columns i, j, the sum of squares, and the term. For 1 and 1 the squares give 2 and the term 1.7327. For 1 and 3 and "
            "for 3 and 1 they give 10 and 0.0073 each. For 3 and 3 they give 18 and 0.0002. The rows for 1 and 5 and for 5 and 1 have question marks.")
def add(c):
    c.view(0, 10.8, 0, 4.8)
    heads = ("i", "j", "i^2+j^2", r"\text{term}")
    cols = (1.2, 3.4, 6.0, 9.0)
    for x, h in zip(cols, heads, strict=True):
        c.label((x, 4.4), h, pos="center", gap=0)
    c.segment((0.2, 4.0), (10.6, 4.0), width=0.7)
    rows = ((1, 1, 2, "1.7327"), (1, 3, 10, "0.0073"), (3, 1, 10, "0.0073"), (3, 3, 18, "0.0002"), (1, 5, 26, "?"), (5, 1, 26, "?"))
    for k, row in enumerate(rows):
        y = 3.5 - 0.62 * k
        for x, v in zip(cols, row, strict=True):
            c.label((x, y), str(v), pos="center", gap=0, color=WRONG if v == "?" else "ink")


@figure("m2-06-problem-flat-ions", size=(FULL, 1.45), kind="drawing",
        alt="Two long rows of ions, one above the other, at the distance of one step. The signs change along each row and from row to row. One ion of "
            "the lower row is marked. Its distances to the nearest ions are 1, the root of 2, and 2.")
def flat(c):
    page(c, FULL, 1.45)
    s, x0, y0 = 1.25, 6.73, 1.25
    for j in (0, 1):
        for i in range(-4, 5):
            ion(c, (x0 + i * s, y0 + j * s), (i + j) % 2 == 0, 0.38, faint=abs(i) == 4)
        for x in (0.75, 12.7):
            c.label((x, y0 + j * s), r"\cdots", pos="center", gap=0)
    c.circle((x0, y0), 0.42, color="ink", width=1.4)
    for q, words, pos in (((1, 0), "1", "below"), ((1, 1), r"\sqrt2", "right"), ((2, 0), "2", "below")):
        a, b = np.array([x0, y0]), np.array([x0 + q[0] * s, y0 + q[1] * s])
        if q == (1, 1):
            c.segment(a + 0.27 * (b - a), a + 0.83 * (b - a), color=WRONG, width=0.9)
            c.label(a + 0.56 * (b - a), words, pos="above left", gap=0, color=WRONG, size="footnotesize")
        else:
            c.arrow((x0, y0 - 0.62 - 0.02 * q[0] - (0.0 if q[0] == 1 else 0.38)), (b[0], y0 - 0.62 - 0.02 * q[0] - (0.0 if q[0] == 1 else 0.38)), both=True, color=WRONG, width=0.7)
            c.label((b[0], y0 - 0.64 - (0 if q[0] == 1 else 0.38)), words, pos="right", gap=3, color=WRONG, size="footnotesize")


