"""M2, Chapter 1, fig:cub-problem-rutile. The box of rutile from above and from the side, on one scale, each with one plane as a line."""

from _m2_01 import CELL, FULL, ONE, W, page, panels, words
from chb.figlib import figure

A1, C1 = float(CELL["9004141"]["a_pm"]), float(CELL["9004141"]["c_pm"])
assert (A1, C1) == (459.3, 295.9)
K = 3.1 / A1


@figure("m2-01-problem-tetragonal-cell", size=(FULL, 2.2), kind="drawing",
        alt="Left: a square with two sides of 459.3 pm and a line from one end of the side a to the end of the side b, named (110). Right: a rectangle, 459.3 pm wide and 295.9 pm high, with a line from the end of a to the end of c, named (101).")
def f(c):
    page(c, FULL, 2.2)
    x = panels(c, (0.05, 6.75, W - 0.05), 0.1, 4.95, ("from above", "from the side"))
    for m, h, side, name in ((x[0], A1, "$b$", "(110)"), (x[1], C1, "$c$", "(101)")):
        w, v = A1 * K, h * K
        o = (m - w / 2 + 0.3, 2.75 - v / 2)
        c.polygon([o, (o[0] + w, o[1]), (o[0] + w, o[1] + v), (o[0], o[1] + v)], fill="white", color="ink", width=1.2)
        c.segment((o[0] + w, o[1]), (o[0], o[1] + v), color=ONE, width=2.0)
        words(c, o[0] + 0.62 * w, o[1] + 0.62 * v, name, ONE)
        words(c, o[0] + w / 2, o[1] - 0.35, f"$a$ = {A1} pm")
        words(c, o[0] - 0.15, o[1] + v / 2 + 0.22, side + " =", pos="left")
        words(c, o[0] - 0.15, o[1] + v / 2 - 0.22, f"{h} pm", pos="left")
