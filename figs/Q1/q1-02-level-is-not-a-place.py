"""Q1, Chapter 2, fig:box-level-is-not-a-place. The levels, the function over the box, and the usual drawing that lays both on each other."""

from _q1_02 import FULL, GREY, INK, TOTAL, frame, hard, level, math, np, page, text, upright, wave

from chb.figlib import figure

H = 2.85


@figure("q1-02-level-is-not-a-place", size=(FULL, H), kind="graph",
        alt="Three drawings. Left: an energy axis with two short lines at 0.38 and 1.50 electronvolts, and no place in it. Middle: the function of the second level over the box, with its own axis from "
            "minus to plus. Right: the function drawn on the line of its level, with both axes in one picture.")
def apart(c):
    page(c, FULL, H)
    y0, y1 = 0.95, 5.75
    f = frame(c, (0, 1), (0, 2.1), (1.0, y0, 2.6, y1))
    upright(c, f, (0, 1, 2), grid=False)
    for j in (1, 2):
        c.segment(f(0.35, level(j)), f(1, level(j)), color=TOTAL, width=2.0)
        text(c, *f(1, level(j)), rf"$j = {j}$", INK, "right", gap=3)
    text(c, 2.0, 0.45, "energies only", INK)

    a, b, base = 5.1, 8.3, 3.2
    hard(c, a, b, y0 + 0.45, y1 - 0.45, bottom=False)
    c.segment((a, base), (b, base), color=GREY, width=0.6)
    wave(c, [(a + (b - a) * x, base + 1.35 * math.sin(2 * math.pi * x)) for x in np.linspace(0, 1, 300)], base)
    text(c, a - 0.35, base, "0", INK, "left", gap=1)
    text(c, a - 0.35, base + 1.35, r"$\psi$", INK, "left", gap=1)
    text(c, (a + b) / 2, 0.45, "a function over the box", INK)

    g = frame(c, (0, 1), (0, 2.1), (10.1, y0, 13.0, y1))
    hard(c, 10.1, 13.0, y0, y1, w=0.22)
    for j in (1, 2):
        base = g(0, level(j))[1]
        c.segment(g(0, level(j)), g(1, level(j)), color=TOTAL, width=0.8)
        wave(c, [(g(x, 0)[0], base + 0.62 * math.sin(j * math.pi * x)) for x in np.linspace(0, 1, 300)], base)
    text(c, 11.55, 0.45, "both in one drawing", INK)
