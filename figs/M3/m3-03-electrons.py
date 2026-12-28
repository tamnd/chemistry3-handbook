"""M3, Chapter 3, Section 3.3: where light stops, the wave of an electron, two ways to a picture, and what bright means."""

import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    EDGE,
    GREY,
    RED,
    SHORE,
    SOFT,
    VIOLET,
    bar,
    bold,
    columns,
    grains,
    grey,
    page,
    panel,
    rows,
    say,
    scan,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def bessel(x):
    """The Bessel function J1 from its integral."""
    t = (np.arange(400) + 0.5) * math.pi / 400
    return np.cos(t - np.outer(np.atleast_1d(x), np.sin(t))).mean(axis=1)


def spot(u):
    """The brightness behind a round lens; u is the way from the middle in units of the smallest distance."""
    x = np.maximum(np.abs(np.atleast_1d(u)) * 3.8317, 1e-6)
    return (2 * bessel(x) / x) ** 2


@figure("m3-03-two-stripes-too-close", size=(FULL, 3.05), aspect="auto", kind="graph",
        alt="Three rows. On the left a grey strip, on the right the curve of the brightness, both for two bright points. At twice the limit there are "
            "two spots with a dark gap. At the limit two tops with a shallow valley between them. At half the limit one broad spot.")
def two(c):
    page(c, FULL, 3.05)
    u = np.linspace(-3, 3, 481)
    for k, (gap, name) in enumerate(((2, "twice the limit"), (1, "the limit"), (0.5, "half the limit"))):
        y = 5.15 - 2.4 * k
        one, two_ = spot(u - gap / 2), spot(u + gap / 2)
        both = one + two_
        both = both / both.max()
        x0, w = 0.2, 5.2 / 120
        for i in range(120):
            v = float(both[i * 4 + 2])
            c.path([(x0 + w * i, y + 0.35), (x0 + 5.2, y + 0.35), (x0 + 5.2, y + 1.35), (x0 + w * i, y + 1.35)], color=None, closed=True, fill=grey(0.05 + 0.92 * v))
        c.rounded_rect(x0, y + 0.35, x0 + 5.2, y + 1.35, 0.01, color=EDGE, width=0.8, fill=None)
        f = ph.Frame(c, (-3, 3), (0, 1.05), box=(5.9, y, 10.7, y + 1.95))
        c.segment(f(-3, 0), f(3, 0), color="ink", width=0.6)
        top = float((one + two_).max())
        c.path(f.pts(u, one / top), color=SHORE, width=0.8, dash="dashed")
        c.path(f.pts(u, two_ / top), color=SHORE, width=0.8, dash="dashed")
        c.path(f.pts(u, both), color=BLUE, width=1.5)
        say(c, 10.95, y + 0.9, name, pos="right")
    say(c, 2.8, 7.45, bold("what you see"))
    say(c, 8.3, 7.45, bold("brightness"))


def wave(volts, whole=True):
    """The wavelength of an electron in pm."""
    return 1226.4 / np.sqrt(volts * (1 + (volts / 1.022e6 if whole else 0)))


@figure("m3-03-wave-of-an-electron", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph with steps of ten on both axes. The wavelength falls from 123 picometres at 100 volts to 0.87 at a million volts. A broken line "
            "leaves out the bracket and lies a little higher at the right end. Marked: 9.94 pm at 15 kV and 2.51 pm at 200 kV.")
def electron(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (2, 6), (-0.35, 2.4), box=(1.5, 1.15, 10.4, 6.6))
    for k, name in zip(range(2, 7), ("100", "1000", "10 000", "100 000", "1 000 000")):
        c.segment(f(k, -0.35), f(k, 2.4), color="#CBD5E1", width=0.6)
        say(c, f(k, 0)[0], 0.85, name)
    for k, name in ((0, "1"), (1, "10"), (2, "100")):
        c.segment(f(2, k), f(6, k), color="#CBD5E1", width=0.6)
        say(c, 1.35, f(2, k)[1], name, pos="left")
    c.path([f(2, 2.4), f(2, -0.35), f(6, -0.35)], color="ink", width=0.8)
    v = np.linspace(2, 6, 200)
    c.path(f.pts(v, np.log10(wave(10 ** v, False))), color=GREY, width=1.1, dash="dashed")
    c.path(f.pts(v, np.log10(wave(10 ** v))), color=BLUE, width=1.6)
    for volts, name in ((15e3, "9.94 pm at 15 kV"), (200e3, "2.51 pm at 200 kV")):
        put = f(math.log10(volts), math.log10(wave(volts)))
        c.circle(put, 0.09, fill="white", color=BLUE, width=1.4)
        say(c, put[0] + 0.2, put[1] + 0.28, name, pos="right")
    say(c, 5.95, 0.3, "voltage in volts")
    say(c, 0.35, 6.95, r"$\lambda$ in pm", pos="right")
    say(c, *(f(6, math.log10(wave(1e6, False))) + np.array([0.12, 0.12])), "without bracket", pos="right", color=GREY)
    say(c, *(f(6, math.log10(wave(1e6))) + np.array([0.12, -0.14])), "with bracket", pos="right", color=BLUE)


@figure("m3-03-scan-or-shine-through", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Two panels. On the left, scan: a fine beam from above meets a surface, electrons go to a counter at the side, and a picture of small "
            "squares is filled up to its sixth row. On the right, through a thin piece: a broad beam goes through a thin piece and a lens to a "
            "screen, and the whole picture is there at once.")
def ways(c):
    page(c, FULL, 3.3)
    panel(c, 0.05, 0.1, 6.65, 8.25, "Scan a surface")
    panel(c, 6.85, 0.1, 13.4, 8.25, "Shine through a thin piece")
    # the scan
    c.path([(1.95, 7.35), (2.25, 7.35), (2.12, 5.0), (2.08, 5.0)], color=None, closed=True, fill=tint(BLUE, 0.35))
    say(c, 2.45, 7.1, "fine beam", pos="right")
    c.path([(0.5, 4.3), (3.6, 4.3), (4.2, 5.0), (1.1, 5.0)], color=EDGE, width=1.0, closed=True, fill="#CBD5E1")
    c.path([(0.5, 4.3), (3.6, 4.3), (4.2, 5.0), (4.2, 4.75), (3.6, 4.05), (0.5, 4.05)], color=EDGE, width=1.0, closed=True, fill="#94A3B8")
    for k in range(3):
        c.segment((1.1 - 0.18 * k, 4.88 - 0.2 * k), (3.85 - 0.18 * k, 4.88 - 0.2 * k), color=BLUE, width=0.6, dash="dashed")
    c.arrow((2.2, 5.0), (4.45, 6.0), color=CLAY, width=1.1)
    c.arrow((2.15, 5.05), (4.4, 6.25), color=CLAY, width=1.1)
    c.rounded_rect(4.5, 5.8, 6.1, 6.55, 0.1, color=CLAY, width=1.0, fill="white")
    say(c, 5.3, 6.17, "counter")
    c.arrow((5.3, 5.75), (5.3, 3.65), color=GREY, width=0.9)
    run, n, s, all_ = random.Random(5), 11, 0.29, grains(0, 0, 11, 11, 3.4, seed=6)
    shade = [0.5 + 0.12 * (2 * run.random() - 1) for _ in all_]
    x0, y0 = 3.1, 0.35
    for j in range(n):
        for i in range(n):
            if j > 5 or (j == 5 and i > 6):
                continue
            p = (i + 0.5, n - j - 0.5)
            near = sorted((math.dist(p, q[0]), k) for k, q in enumerate(all_))
            v = 0.95 if near[1][0] - near[0][0] < 0.75 else shade[near[0][1]]
            x, y = x0 + s * i, y0 + s * (n - 1 - j)
            c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color=None, closed=True, fill=grey(v))
    c.rounded_rect(x0, y0, x0 + s * n, y0 + s * n, 0.01, color=EDGE, width=1.0, fill=None)
    c.rounded_rect(x0 + 6 * s, y0 + 5 * s, x0 + 7 * s, y0 + 6 * s, 0.01, color=RED, width=1.4, fill=None)
    rows(c, 1.55, 2.2, ["one point", "after the other"])
    # the thin piece
    for k in range(6):
        x = 8.05 + 0.3 * k
        c.arrow((x, 7.35), (x, 6.5), color=BLUE, width=1.0)
    say(c, 10.0, 7.05, "broad beam", pos="right")
    c.rounded_rect(7.75, 6.2, 9.85, 6.38, 0.03, color=EDGE, width=1.0, fill="#94A3B8")
    say(c, 10.0, 6.29, "thin piece", pos="right")
    for k in range(6):
        x = 8.05 + 0.3 * k
        c.path([(x, 6.15), (x, 5.0), (8.8, 4.25), (8.8 + 1.45 * (8.8 - x) / 0.75, 3.3)], color=tint(BLUE, 0.35), width=0.9)
    c.path([(7.7 + 2.2 * t, 5.0 + 0.2 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)] + [(9.9 - 2.2 * t, 5.0 - 0.2 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)],
           color=VIOLET, width=1.1, closed=True, fill=tint(VIOLET, 0.8))
    say(c, 10.1, 5.0, "lens (a magnet)", pos="right")
    columns(c, 7.2, 0.35, 10.4, 3.25, step=0.36, r=0.085)
    rows(c, 11.9, 2.0, ["the whole", "picture", "at once"])


def solid_with_rim(c):
    ground = [(0.6, 1.95), (0.6, 4.3), (8.0, 4.3), (8.0, 1.95)]
    c.path(ground, color=EDGE, width=1.1, closed=True, fill="#E2E8F0")


@figure("m3-03-edges-look-bright", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A solid in cut, with a flat top and a steep side on the right. A beam enters the flat place and another one enters close to the rim. Below "
            "the surface each makes a cloud of dots. In the flat place only dots near the top get out. At the rim dots get out at the top and at the side. "
            "A strip below is grey under the flat place and nearly white under the rim.")
def edges(c):
    page(c, FULL, 2.7)
    solid_with_rim(c)
    run, deep, cloud = random.Random(4), 2.1, []
    while len(cloud) < 85:                                                                # a cloud like a drop, narrow at the top
        t, u = deep * run.random(), 1.1 * (2 * run.random() - 1)
        if abs(u) < 1.1 * math.sin(math.pi * (t / deep) ** 0.8) and all(math.dist((t, u), q) > 0.11 for q in cloud):
            cloud.append((t, u))
    for x in (2.6, 7.55):
        c.path([(x - 0.07, 6.3), (x + 0.07, 6.3), (x + 0.03, 4.3), (x - 0.03, 4.3)], color=None, closed=True, fill=BLUE)
        for t, u in cloud:
            p = (x + u, 4.3 - t)
            top, side = t < 0.36, 8.0 - p[0] < 0.36
            if p[0] > 7.95:
                continue
            c.circle(p, 0.05, n=12, fill=CLAY if top or side else "white", color=CLAY if top or side else GREY, width=0.7)
            if side and t > 0.2:
                c.arrow((8.06, p[1]), (8.75, p[1] + 0.25 * u), color=CLAY, width=0.8)
            elif top:
                c.arrow((p[0], 4.36), (p[0] + 1.4 * u + (0.12 if u > 0 else -0.12), 5.2), color=CLAY, width=0.8)
    say(c, 2.6, 6.6, "flat place")
    say(c, 7.45, 6.6, "rim")
    for x0, x1, v in ((0.6, 6.9, 0.55), (6.9, 8.0, 0.95), (8.0, 9.4, 0.15)):
        c.path([(x0, 0.75), (x1, 0.75), (x1, 1.45), (x0, 1.45)], color=None, closed=True, fill=grey(v))
    c.rounded_rect(0.6, 0.75, 9.4, 1.45, 0.01, color=EDGE, width=0.9, fill=None)
    say(c, 5.0, 0.38, "shade in the picture")
    c.arrow((10.0, 5.6), (10.6, 5.6), color=BLUE, width=1.6)
    say(c, 10.8, 5.6, "beam", pos="right")
    c.circle((10.3, 4.8), 0.07, n=20, fill=CLAY, color=CLAY)
    say(c, 10.8, 4.8, "gets out", pos="right")
    c.circle((10.3, 4.0), 0.07, n=20, fill="white", color=GREY, width=0.8)
    say(c, 10.8, 4.0, "stays inside", pos="right")


HEAVY = (9, 21, 30)


@figure("m3-03-heavy-looks-bright", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="The same field of grains twice. On the left all grains have about one grey, with bright rims and dark holes. On the right there are no "
            "bright rims, and three grains are much brighter than the others.")
def heavy(c):
    page(c, FULL, 2.55)
    say(c, 3.3, 6.15, bold("slow electrons"))
    say(c, 10.15, 6.15, bold("fast electrons that turned round"))
    scan(c, 0.1, 0.7, 6.55, 5.8, 1.2, seed=12, holes=7)
    scan(c, 6.95, 0.7, 13.4, 5.8, 1.2, seed=12, holes=7, spread=0.03, bright=HEAVY, rims=False)
    say(c, 3.3, 0.33, "borders and holes")
    say(c, 10.15, 0.33, "bright: heavier atoms")


@figure("m3-03-check-which-picture", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two grey pictures. The left one shows grains with rims and a few dark holes, a bar of 5 micrometres, and one grain that is much brighter than the "
            "others all over. The right one shows bright spots in rows, in two fields that lean differently, with a border between them, and a bar of 1 nanometre.")
def which(c):
    page(c, FULL, 2.5)
    x0 = 0.1
    scan(c, x0, 0.65, x0 + 6.45, 6.2, 1.25, seed=15, holes=6, bright=(13,), rim=0.75)
    bar(c, x0 + 0.3, 0.85, 1.45, "5 µm")
    columns(c, 6.95, 0.65, 13.4, 6.2, step=0.42, r=0.1, border=False)
    bar(c, 7.25, 0.85, 1.6, "1 nm")
    say(c, 3.3, 0.3, "left")
    say(c, 10.15, 0.3, "right")
