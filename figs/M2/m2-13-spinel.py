"""M2, Chapter 13: the two kinds of places in spinel, the number u, and normal and inverse. Data: data/M2/frames/extract."""

import csv
import itertools
import math
from pathlib import Path

from _m2_13 import *  # noqa: F403
from _m2_13 import FULL, GREY, LARGE, NIGHT, ONE, RED, SMALL, W, WRONG, Solid, even, legend, np, oxide, page, panel, panels, shade, tint, words
from chb.figlib import figure
from chb.figlib import physics as pl

DATA = Path(__file__).resolve().parents[2] / "data/M2/frames/extract"


@figure("m2-13-one-eighth-one-half", size=(FULL, 2.3), kind="drawing",
        alt="Two fields of small boxes. Left: 64 boxes for the small holes, 8 of them filled. Right: 32 boxes for the large holes, 16 of them filled.")
def share(c):
    page(c, FULL, 2.3)
    x = panels(c, even(2), 0.75, 5.0, ("64 small holes", "32 large holes"))
    for m, (cols, rows, full, col) in zip(x, ((16, 4, 8, SMALL), (8, 4, 16, LARGE)), strict=True):
        d = 0.36 if cols == 16 else 0.62
        for i, j in itertools.product(range(cols), range(rows)):
            p = (m + (i - (cols - 1) / 2) * d, 2.85 + (j - (rows - 1) / 2) * d * (1.9 if cols == 16 else 1.1))
            on = (i % 8 == 2 * j % 8) if cols == 16 else (i + j) % 2 == 0
            r = 0.14 if cols == 16 else 0.24
            c.rounded_rect(p[0] - r, p[1] - r, p[0] + r, p[1] + r, 0.03, fill=col if on else "white", color=col, width=0.8)
        assert full == (8 if cols == 16 else 16)
        words(c, m, 0.35, "8 filled, one eighth" if cols == 16 else "16 filled, one half", col)


ODD = ((0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1))
EVEN = ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))


@figure("m2-13-spinel-in-eight-blocks", size=(FULL, 2.95), kind="crystal",
        alt="Three panels. Left: a cube cut into eight blocks in two colours that take turns. Middle: one block with a metal ion in the middle and four oxide ions around it at the corners of a tetrahedron. Right: a block of the other kind, with four metal ions and four oxide ions in turn at the corners of a little cube. Small dots at four corners of each block are more filled small holes.")
def blocks(c):
    page(c, FULL, 2.95)
    x = panels(c, even(3), 0.75, 6.75, ("eight blocks", "one small hole", "four large holes"))
    s = Solid(c, (x[0], 3.75), 1.45, 28, 20, middle=(1, 1, 1))
    for g in itertools.product((0, 1), repeat=3):
        s.body([np.array(g) + v for v in itertools.product((0, 1), repeat=3)], "#E8B27C" if sum(g) % 2 == 0 else "#6BB3AE", opacity=1.0, edge=NIGHT, up=0.0)
    s.paint()
    quarter = np.array((0.25, 0.25, 0.25))
    for i, m in enumerate(x[1:]):
        s = Solid(c, (m, 3.75), 2.65, 28, 18)
        s.box(width=0.9)
        for p in (ODD if i == 0 else EVEN):
            s.disc(p, SMALL, 0.05)
        ox = [quarter + 0.5 * np.array(v) for v in EVEN]
        for p in ox:
            oxide(s, p, 0.1)
        if i == 0:
            s.body(ox, SMALL, opacity=0.35)
            for p in ox:
                s.line((0.5, 0.5, 0.5), p, SMALL, 1.2)
            s.disc((0.5, 0.5, 0.5), SMALL, 0.085, up=2)
        else:
            me = [quarter + 0.5 * np.array(v) for v in ODD]
            for p in me:
                s.disc(p, LARGE, 0.085)
                for q in ox:
                    if abs(np.linalg.norm(p - q) - 0.5) < 0.01:
                        s.line(p, q, GREY, 1.4)
        s.paint()
    legend(c, 0.32, ((SMALL, "in a small hole"), (LARGE, "in a large hole"), (RED, "oxide")), step=4.1, x=1.7)


def two(u, a=808.36):
    return math.sqrt(3) * (u - 0.125) * a, a * math.sqrt((0.5 - u) ** 2 + 2 * (u - 0.25) ** 2)


@figure("m2-13-oxygen-has-room", size=(FULL, 2.8), kind="graph",
        alt="A graph with u from 0.246 to 0.268 to the right and the distance from metal to oxygen upwards. The line for the small place rises from 169 to 200 picometres, the line for the large place falls from 205 to 189. They cross near 0.2625. A broken line stands at 0.25. Dots at 0.2617 show the measured values 191.4 and 193.1.")
def room(c):
    page(c, FULL, 2.8)
    f = pl.Frame(c, (0.246, 0.268), (168, 208), box=(1.4, 1.15, W - 3.4, 6.4))
    f.axes(x="", y="", xticks=[], yticks=[170, 180, 190, 200])
    for t in (0.25, 0.255, 0.26, 0.265):
        c.segment(f(t, 168), f(t, 168) - (0, 0.1), color=NIGHT, width=0.8)
        words(c, f(t, 0)[0], 0.8, f"{t:.3f}")
    c.segment(f(0.25, 168), f(0.25, 208), color=GREY, width=1.0, dash="dashed")
    us = np.linspace(0.246, 0.268, 60)
    for k, (col, name) in enumerate(((SMALL, "small place"), (LARGE, "large place"))):
        c.path([f(u, two(u)[k]) for u in us], color=col, width=2.0)
        p = f(0.268, two(0.268)[k])
        words(c, p[0] + 0.15, p[1] + (0.1 if k == 0 else -0.05), name, col, pos="right")
    v = two(0.2617)
    assert (round(v[0], 1), round(v[1], 1)) == (191.4, 193.1)
    c.segment(f(0.2617, 168), f(0.2617, 208), color=ONE, width=0.9, dash="dotted")
    for y, col in zip(v, (SMALL, LARGE), strict=True):
        c.point(f(0.2617, y), color=col, r=3.6)
    words(c, f(0.2617, 0)[0] - 0.1, 6.1, "measured", ONE, pos="left")
    words(c, f(0.25, 0)[0] + 0.12, 1.45, "perfect stack", GREY, pos="right")
    words(c, 0.1, 6.75, "distance to oxygen, pm", pos="right")
    words(c, (1.4 + W - 3.4) / 2, 0.28, r"$u$")


@figure("m2-13-normal-to-inverse", size=(FULL, 3.3), kind="graph",
        alt="Ten spinels in ten rows with a dot at their u. Six normal ones, from magnesium vanadite at 0.2598 to spinel at 0.2624, are to the right of the broken line at 0.2555. Of the four inverse ones, magnetite at 0.2548 and magnesium gallate at 0.254 are to the left, nickel aluminate at 0.256 and nickel ferrite at 0.2573 to the right.")
def order(c):
    page(c, FULL, 3.3)
    rows = list(csv.DictReader((DATA / "spinels.csv").open()))
    f = pl.Frame(c, (0.253, 0.263), (0, 10), box=(2.6, 1.2, W - 2.6, 7.6))
    c.segment(f(0.2555, 0), f(0.2555, 10), color=NIGHT, width=1.1, dash="dashed")
    words(c, f(0.2555, 0)[0], 7.95, "0.2555")
    for i, r in enumerate(rows):
        y = f(0, 9.5 - i)[1]
        col = LARGE if r["order"] == "normal" else WRONG
        c.segment((2.6, y), (W - 2.6, y), color="#CBD5E1", width=0.6)
        name = "".join(rf"$_{ch}$" if ch.isdigit() else ch for ch in r["formula"])
        words(c, 0.1, y, name, pos="right")
        c.point(f(float(r["u"]), 9.5 - i), color=col, r=4)
        words(c, W - 2.4, y, r["order"], col, pos="right")
    c.segment((2.6, 1.2), (W - 2.6, 1.2), color=NIGHT, width=0.8)
    for t in (0.254, 0.256, 0.258, 0.26, 0.262):
        c.segment((f(t, 0)[0], 1.2), (f(t, 0)[0], 1.08), color=NIGHT, width=0.8)
        words(c, f(t, 0)[0], 0.8, f"{t:.3f}")
    words(c, W / 2, 0.28, r"$u$")
    assert sum((float(r["u"]) > 0.2555) == (r["order"] == "normal") for r in rows) == 8


@figure("m2-13-check-write-the-filling", size=(FULL, 1.75), kind="drawing",
        alt="A table with three spinels: zinc ferrite, normal; nickel ferrite, inverse; magnesium chromite, normal. The fields for the small place and for the two large places are empty.")
def filling(c):
    page(c, FULL, 1.75)
    xs = (1.7, 4.6, 7.5, 11.2)
    panel(c, 0.1, 0.1, W - 0.1, 4.3, k=0.96)
    for x, t in zip(xs, ("spinel", "order", "small place", "two large places"), strict=True):
        words(c, x, 3.8, r"\textbf{" + t + "}")
    c.segment((0.3, 3.4), (W - 0.3, 3.4), color=GREY, width=0.8)
    for i, (n, o) in enumerate((("ZnFe$_2$O$_4$", "normal"), ("NiFe$_2$O$_4$", "inverse"), ("MgCr$_2$O$_4$", "normal"))):
        y = 2.8 - 1.0 * i
        words(c, xs[0], y, n)
        words(c, xs[1], y, o)
        for a in (xs[2], xs[3] - 0.95, xs[3] + 0.95):
            c.rounded_rect(a - 0.8, y - 0.3, a + 0.8, y + 0.3, 0.06, color=GREY, width=0.7, fill="white", dash="dashed")


_ = (shade, tint)
