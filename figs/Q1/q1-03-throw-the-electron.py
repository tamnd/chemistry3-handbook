"""Q1, Chapter 3, fig:ope-throw-the-electron, the still picture of interactive/throw-the-electron: 60 dots in 20 strips of level 2."""

from _q1_03 import GREY, INK, SQUARE, W90, counts, dot, draws, frame, page, random, square, text, tint

from chb.figlib import figure

H = 2.45
N, STRIPS = 60, 20
XS = draws(square(2), N, 7)
COUNT = counts(XS, STRIPS)
assert sum(COUNT) == N


@figure("q1-03-throw-the-electron", size=(W90, H), kind="graph",
        alt="A graph over the length of a box. Twenty bars show how many of 60 dots fell into each strip. They stand in two uneven groups with a gap in the middle. The curve of the function has two smooth hills, and many "
            "bars are higher or lower than the curve. The dots lie in a band under the axis.")
def throw(c):
    page(c, W90, H)
    f = frame(c, (0, 1), (0, 10), (1.1, 1.7, 9.3, 5.5))
    f.axes("x/L", "", "", "", xticks=(0, 0.25, 0.5, 0.75, 1), xticklabels=[""] * 5, yticks=(0, 5, 10), over=0.25)
    for i, k in enumerate(COUNT):
        a, b = i / STRIPS + 0.003, (i + 1) / STRIPS - 0.003
        if k:
            c.path([f(a, 0), f(b, 0), f(b, k), f(a, k)], closed=True, color=SQUARE, fill=tint(SQUARE, 0.72), width=0.5)
    f.curve(lambda x: N / STRIPS * square(2)(x), 0, 1, color=INK, width=1.5)
    text(c, 1.25, 5.95, "dots in a strip", INK, "right", gap=0)
    rng = random.Random(5)
    for x in XS:
        dot(c, f(x, 0)[0], 0.95 + 0.42 * rng.random(), 0.05)
    for t in (0, 0.25, 0.5, 0.75, 1):
        text(c, f(t, 0)[0], 0.55, f"{t:g}", INK)
    text(c, 9.55, 1.15, "60 dots", SQUARE, "right", gap=0)
    text(c, 9.55, 4.7, "line: what the", INK, "right", gap=0)
    text(c, 9.55, 4.25, "function says", INK, "right", gap=0)
    c.segment((1.1, 0.8), (9.3, 0.8), color=GREY, width=0.5)
