"""M3, Chapter 3: figures of the problems. The lines are measured, the pictures are drawn by us."""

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
    SHORE,
    VIOLET,
    bell,
    bold,
    curve,
    data,
    foot,
    grey,
    lines,
    page,
    panel,
    pattern,
    say,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

COLOURS = "real"


@figure("m3-03-problem-four-samples", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four panels. A, a heap of white powder: glass or crystal? B, a cut through a grey body with a thin yellow layer on it: which metal is in the yellow layer? C, a "
            "grey block with one face that shines and one that is dull: why does this face shine less? D, a brown brick: does it still hold water?")
def four(c):
    page(c, FULL, 3.3)
    for k, (name, ask) in enumerate((("A", "Glass, or a crystal?"), ("B", "Which metal is in the yellow layer?"), ("C", "Why does the right face shine less?"), ("D", "Does the brick still hold water?"))):
        x, y = 0.05 + 6.75 * (k % 2), 4.3 - 4.2 * (k // 2)
        panel(c, x, y, x + 6.6, y + 4.05)
        say(c, x + 0.4, y + 3.65, bold(name))
        say(c, x + 3.3, y + 0.42, ask)
        c.segment((x + 0.7, y + 1.0), (x + 5.9, y + 1.0), color=SHORE, width=1.0)
        if k == 0:
            top = [(x + 1.6 + 3.4 * t, y + 1.03 + 1.7 * math.exp(-((t - 0.5) / 0.22) ** 2)) for t in np.linspace(0, 1, 50)]
            c.path(top, color=EDGE, width=1.0, closed=True, fill="#F8FAFC")
            run = random.Random(2)
            for _ in range(60):
                t = run.random()
                high = 1.6 * math.exp(-((t - 0.5) / 0.22) ** 2)
                c.circle((x + 1.6 + 3.4 * t, y + 1.08 + high * run.random()), 0.025, n=8, fill=GREY, color=None)
        elif k == 1:
            c.path([(x + 1.3, y + 1.03), (x + 5.3, y + 1.03), (x + 5.3, y + 2.5), (x + 1.3, y + 2.5)], color=EDGE, width=1.0, closed=True, fill="#94A3B8")
            c.path([(x + 1.3, y + 2.5), (x + 5.3, y + 2.5), (x + 5.3, y + 2.72), (x + 1.3, y + 2.72)], color=EDGE, width=1.0, closed=True, fill="#EAB308")
            say(c, x + 3.3, y + 1.75, "body, cut open")
            say(c, x + 3.3, y + 3.05, "yellow layer")
        elif k == 2:
            c.path([(x + 1.5, y + 1.03), (x + 3.3, y + 1.03), (x + 3.3, y + 2.7), (x + 1.5, y + 2.7)], color=EDGE, width=1.0, closed=True, fill="#E2E8F0")
            c.path([(x + 3.3, y + 1.03), (x + 4.9, y + 1.5), (x + 4.9, y + 3.17), (x + 3.3, y + 2.7)], color=EDGE, width=1.0, closed=True, fill="#64748B")
            c.path([(x + 1.5, y + 2.7), (x + 3.3, y + 2.7), (x + 4.9, y + 3.17), (x + 3.1, y + 3.17)], color=EDGE, width=1.0, closed=True, fill="#CBD5E1")
            for q in (0.0, 0.28):
                c.segment((x + 1.75 + q, y + 1.5), (x + 2.35 + q, y + 2.4), color="white", width=2.4)
        else:
            c.path([(x + 1.4, y + 1.03), (x + 4.3, y + 1.03), (x + 4.3, y + 2.2), (x + 1.4, y + 2.2)], color=EDGE, width=1.0, closed=True, fill="#B4653F")
            c.path([(x + 4.3, y + 1.03), (x + 5.2, y + 1.65), (x + 5.2, y + 2.82), (x + 4.3, y + 2.2)], color=EDGE, width=1.0, closed=True, fill="#8F4A2B")
            c.path([(x + 1.4, y + 2.2), (x + 4.3, y + 2.2), (x + 5.2, y + 2.82), (x + 2.3, y + 2.82)], color=EDGE, width=1.0, closed=True, fill="#C97B55")


@figure("m3-03-problem-width", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three panels with one line at 35.15 degrees, all of the same height, with a net and a broken line at half the height. The first is broad and "
            "meets the broken line about 0.84 degrees apart, the second about 0.43, the third about 0.14; the third panel is drawn five times as wide.")
def wide(c):
    page(c, FULL, 3.0)
    for k, (name, w, half, step, minor) in enumerate((("powder 1", 0.84, 1.0, 0.5, 0.1), ("powder 2", 0.43, 1.0, 0.5, 0.1), ("powder 3", 0.14, 0.2, 0.1, 0.02))):
        x0 = 0.35 + 4.5 * k
        mid = 35.2 if k < 2 else 35.15
        f = ph.Frame(c, (mid - half, mid + half), (0, 1.1), box=(x0, 1.25, x0 + 3.95, 6.6))
        first = math.ceil((mid - half) / minor - 1e-6)
        for i in range(first, int((mid + half) / minor + 1e-6) + 1):
            v = i * minor
            strong = abs(v / step - round(v / step)) < 1e-6
            c.segment(f(v, 0), f(v, 1.1), color="#94A3B8" if strong else "#E2E8F0", width=0.7 if strong else 0.5)
            if strong:
                say(c, f(v, 0)[0], 0.95, f"{v:.1f}")
        x = np.linspace(*f.xr, 600)
        c.path(f.pts(x, bell(x, 35.15, w)), color=CLAY, width=1.7)
        c.segment(f(f.xr[0], 0.5), f(f.xr[1], 0.5), color=EDGE, width=0.9, dash="dashed")
        c.segment(f(f.xr[0], 0), f(f.xr[1], 0), color="ink", width=0.8)
        say(c, x0 + 1.97, 7.05, bold(name))
    say(c, 6.75, 0.4, r"$2\theta$ in degrees; one small step is 0.1° for powders 1 and 2, and 0.02° for powder 3")


def needles(c, x0, y0, x1, y1, kind, seed):
    """Grains as a lens shows them: blocks or needles."""
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=SHORE, width=0.9, fill="#F8FAFC")
    run, put = random.Random(seed), []
    size = 0.47 if kind == "blocks" else 0.65
    while len(put) < (9 if kind == "blocks" else 15):
        p = (x0 + size + (x1 - x0 - 2 * size) * run.random(), y0 + size + (y1 - y0 - 2 * size) * run.random())
        if all(math.dist(p, q) > (0.62 if kind == "blocks" else 0.33) for q in put):
            put.append(p)
    for p in put:
        a = math.pi * run.random()
        u, v = (0.27, 0.22) if kind == "blocks" else (0.6, 0.055)
        lean = 0.1 if kind == "blocks" else 0
        pts = [(-u - lean, -v), (u - lean, -v), (u + lean, v), (-u + lean, v)]
        c.path([(p[0] + s * math.cos(a) - t * math.sin(a), p[1] + s * math.sin(a) + t * math.cos(a)) for s, t in pts], color=EDGE, width=0.8, closed=True, fill="white")


def ions(c, x0, y0, x1, y1, kind):
    """Calcium (large) and carbonate (three small balls round one) in a row pattern: tidy in both, but closer in the second."""
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=SHORE, width=0.9, fill="white")
    nx, ny = (4, 4) if kind == "calcite" else (4, 5)
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + (i + 0.5) * (x1 - x0) / nx, y0 + (j + 0.5) * (y1 - y0) / ny
            if (i + j) % 2 == 0:
                c.circle((x, y), 0.2, n=30, fill="#94A3B8", color=EDGE, width=0.8)
            else:
                turn = 90 if kind == "calcite" else (90 if j % 2 else 270)
                for k in range(3):
                    a = math.radians(turn + 120 * k)
                    c.circle((x + 0.15 * math.cos(a), y + 0.15 * math.sin(a)), 0.11, n=24, fill=tint(CLAY, 0.6), color=CLAY, width=0.7)
                c.circle((x, y), 0.07, n=20, fill=EDGE, color=EDGE)


@figure("m3-03-problem-two-powders", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="Two rows. In each: grains under a lens, a pattern between 20 and 50 degrees, and a drawing of the ions. In the upper row the grains are blocks and the strongest line "
            "stands at 29.4 degrees. In the lower row the grains are needles, the strongest lines stand at 26.2, 27.2 and 45.9 degrees, and the ions stand closer.")
def powders(c):
    page(c, FULL, 3.35)
    for x, words in ((1.45, "with a lens"), (6.75, "lines of the powder"), (12.05, "as particles")):
        say(c, x, 8.15, bold(words))
    for k, (solid, grain) in enumerate((("CaCO3-calcite", "blocks"), ("CaCO3-aragonite", "needles"))):
        y = 4.65 - 3.75 * k
        needles(c, 0.1, y, 2.9, y + 3.1, grain, 7 + k)
        f = foot(c, (3.3, y + 0.35, 10.2, y + 3.05), 20, 50, range(20, 51, 5), words="", top=1.08)
        pattern(c, f, lines(solid), BLUE if k == 0 else VIOLET, wide=0.3)
        ions(c, 10.65, y, 13.4, y + 3.1, "calcite" if k == 0 else "aragonite")
    say(c, 6.75, 0.35, r"$2\theta$ in degrees")
    c.circle((10.75, 0.35), 0.15, n=30, fill="#94A3B8", color=EDGE, width=0.8)
    say(c, 11.0, 0.35, r"$\mathrm{Ca^{2+}}$", pos="right")
    c.circle((12.15, 0.35), 0.11, n=30, fill=tint(CLAY, 0.6), color=CLAY, width=0.8)
    say(c, 12.35, 0.35, "oxygen", pos="right")


@figure("m3-03-problem-unknown-white", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Four panels. Peaks at 525 and 1254 electronvolts. A mass curve that falls near 400 degrees Celsius from 100 to about 69 percent. A pattern whose first "
            "line stands at 18.6 degrees and whose strongest stands at 38.0. A grey picture of thin flat plates with six sides.")
def unknown(c):
    page(c, FULL, 3.4)
    at = [(0.05, 4.4), (6.8, 4.4), (0.05, 0.1), (6.8, 0.1)]
    for (x, y), name in zip(at, ("Elements", "Mass", "Lines", "Picture by scan")):
        panel(c, x, y, x + 6.6, y + 4.15, name)
    f = foot(c, (0.5, 5.3, 6.3, 7.95), 0, 2.2, (0, 0.5, 1, 1.5, 2), numbers=False, words="", top=1.25)
    e = data.energies()
    pattern(c, f, [(e["O"][1] / 1000, 0.6), (e["Mg"][1] / 1000, 1.0)], GREY, wide=0.09, noise=0.02)
    for v in (0, 500, 1000, 1500, 2000):
        say(c, f(v / 1000, 0)[0], 5.0, f"{v}")
    say(c, *(f(0.525, 0.6) + np.array([0, 0.3])), "525 eV")
    say(c, *(f(1.254, 0.95) + np.array([0.18, 0])), "1254 eV", pos="right")
    f = ph.Frame(c, (0, 800), (60, 104), box=(7.7, 5.3, 12.9, 7.95))
    for v in (60, 70, 80, 90, 100):
        c.segment(f(0, v), f(800, v), color="#CBD5E1", width=0.6)
        say(c, 7.6, f(0, v)[1], f"{v}", pos="left", size="footnotesize")
    for v in range(0, 801, 200):
        say(c, f(v, 0)[0], 5.0, f"{v}")
    c.path([f(0, 104), f(0, 60), f(800, 60)], color="ink", width=0.7)
    t = np.linspace(20, 800, 400)
    c.path(f.pts(t, 100 * curve("Mg(OH)2", t)), color=GREY, width=1.8)
    say(c, 12.9, 7.35, "percent", pos="left")
    say(c, 12.9, 6.75, "against °C", pos="left")
    f = foot(c, (0.5, 0.95, 6.3, 3.5), 15, 65, range(20, 61, 10), words="", top=1.15)
    pattern(c, f, lines("Mg(OH)2"), GREY, wide=0.55, width=0.9)
    say(c, 3.4, 0.36, r"$2\theta$ in degrees; first line at 18.6")
    x0, y0, x1, y1 = 7.1, 0.35, 13.1, 3.6
    c.rounded_rect(x0, y0, x1, y1, 0.02, color=EDGE, width=1.0, fill=grey(0.3))
    run = random.Random(5)
    for k in range(17):
        p = (x0 + 0.85 + (x1 - x0 - 1.7) * ((k * 0.618) % 1), y1 - 0.6 - (y1 - y0 - 1.2) * k / 16)
        r, a, flat, lean = 0.62 + 0.12 * run.random(), math.pi * run.random(), 0.42 + 0.3 * run.random(), 0.9 * (run.random() - 0.5)
        pts = []
        for q in range(6):
            u, v = r * math.cos(a + math.pi * q / 3), flat * r * math.sin(a + math.pi * q / 3)
            pts.append((p[0] + u * math.cos(lean) - v * math.sin(lean), p[1] + u * math.sin(lean) + v * math.cos(lean)))
        c.path([(u, v - 0.07) for u, v in pts], color=grey(0.9), width=0.8, closed=True, fill=grey(0.75))
        c.path(pts, color=grey(0.93), width=0.9, closed=True, fill=grey(0.5 + 0.14 * run.random()))
