"""Q1, Chapter 10, fig:ion-problem-triangle. Three protons with one and with two electrons, and the levels of three functions."""

from _q1_10 import GREY, INK, KINETIC, NARROW, PLUS, SQUARE, figure, math, page, proton, text, tint

H = 2.6
A3, B3, S = -0.081, -0.160, 0.458
LOW, UP = (A3 + 2 * B3) / (1 + 2 * S), (A3 - B3) / (1 - S)
assert round(LOW, 3) == -0.209 and round(UP, 3) == 0.146


@figure("q1-10-problem-triangle-of-protons", size=(NARROW, H), kind="drawing",
        alt="Left, two triangles of three protons in a cloud, the first with one electron and the second with two. Right, energy levels: three equal levels of the separate functions, joined by dashed lines to one low level and two equal levels higher up.")
def triangle(c):
    page(c, NARROW, H)
    for i, (x, words) in enumerate(((1.75, "one electron"), (5.15, "two electrons"))):
        y = 3.5
        c.circle((x, y), 1.4, n=70, color=SQUARE, width=0.8, fill=tint(SQUARE, 0.85))
        p = [(x + 0.8 * math.cos(math.radians(a)), y + 0.8 * math.sin(math.radians(a))) for a in (90, 210, 330)]
        for a, b in zip(p, p[1:] + p[:1]):
            c.segment(a, b, color=GREY, width=0.7, dash="dashed")
        for q in p:
            proton(c, *q, 0.15)
        for j in range(i + 1):
            c.circle((x + (0 if i == 0 else 0.28 * (2 * j - 1)), y - 0.05), 0.09, n=24, color=None, fill=SQUARE)
        text(c, x, 1.5, words, size="small")
    y0, k = 3.05, 6.0                                             # cm of the zero of the scale, cm for a hartree
    c.path([(7.5, 1.2), (7.5, 5.7)], color=INK, width=0.6, arrow="->")
    text(c, 7.5, 5.9, "energy", pos="right", gap=0)
    for j in range(3):
        c.segment((8.0 + 0.55 * j, y0 + k * A3), (8.42 + 0.55 * j, y0 + k * A3), color=INK, width=2.0)
    for v, a in ((LOW, ((10.9, 11.5),)), (UP, ((10.5, 11.1), (11.3, 11.9)))):
        c.segment((9.55, y0 + k * A3), (a[0][0], y0 + k * v), color=GREY, width=0.7, dash="dashed")
        for m, n in a:
            c.segment((m, y0 + k * v), (n, y0 + k * v), color=PLUS if v == LOW else KINETIC, width=2.4)
    text(c, 8.75, y0 + k * A3, "three functions", pos="below", gap=5)
    text(c, 11.2, y0 + k * UP, "two equal", KINETIC, "above", gap=5)
    text(c, 11.2, y0 + k * LOW, "one low", PLUS, "below", gap=5)
