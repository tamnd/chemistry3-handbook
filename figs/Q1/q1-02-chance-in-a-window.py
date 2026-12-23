"""Q1, Chapter 2, fig:box-chance-in-a-window, the still picture of interactive/chance-in-a-window: a window over the square of level 2."""

from _q1_02 import INK, MOST, SQUARE, chance, frame, page, psi, text, tint, under

from chb.figlib import FILL, figure

H = 2.5
A, B = 0.15, 0.35
assert round(chance(2, A, B), 3) == 0.351


@figure("q1-02-chance-in-a-window", size=(MOST, H), kind="graph",
        alt="The square of the second function of a box with its two hills. A window from 0.15 to 0.35 of the length lies over the first hill, and the area in it is filled: a chance of 0.35.")
def window(c):
    page(c, MOST, H)
    f = frame(c, (0, 1), (0, 2.1), (1.1, 0.95, 8.3, 5.3))
    f.axes("x/L", r"\psi^2", "", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 1, 2), over=0.25)
    c.path([f(A, 0), f(B, 0), f(B, 2.1), f(A, 2.1)], closed=True, color=None, fill=tint(INK, 0.93), layer=FILL)
    g = lambda x: psi(2, x) ** 2
    under(c, f, g, A, B, k=0.6)
    f.curve(g, 0, 1, color=SQUARE, width=2.0)
    for x in (A, B):
        c.segment(f(x, 0), f(x, 2.1), color=INK, width=1.0)
    text(c, 9.6, 4.6, "level 2", INK, "right", gap=0)
    text(c, 9.6, 3.9, "window from", INK, "right", gap=0)
    text(c, 9.6, 3.45, "0.15 to 0.35", INK, "right", gap=0)
    text(c, 9.6, 2.75, "chance 0.35", SQUARE, "right", gap=0, size="normalsize")
