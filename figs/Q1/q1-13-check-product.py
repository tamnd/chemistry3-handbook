"""Q1, Chapter 13, fig:scf-check-product. A narrow bell, a wide bell, and three places for the centre of the product."""
from _q1_13 import ONE, TWO, frame, math, page

from chb.figlib import figure


@figure("q1-13-check-product", size=(5.0, 1.9), kind="graph",
        alt="A narrow bell at 0 and a wide bell at 2 bohr on one line. Three places between them are marked: A at 0.5, B at 1.0 and C at 1.5 bohr.")
def places(c):
    page(c, 5.0, 1.9)
    f = frame(c, (-3, 6), (0, 1), (0.5, 1.15, 11.4, 4.55))
    f.axes("x", "", "a_0", xticks=range(-3, 7), yticks=(), grid=False, over=0.2)
    f.curve(lambda x: math.exp(-1.5 * x * x), -3, 6, color=ONE, width=1.6)
    f.curve(lambda x: math.exp(-0.5 * (x - 2) ** 2), -3, 6, color=TWO, width=1.6)
    c.label(f(-0.62, 0.7), "g = 1.5", pos="left", color=ONE)
    c.label(f(3.0, 0.7), "g = 0.5", pos="right", color=TWO)
    for x, name in ((0.5, "A"), (1.0, "B"), (1.5, "C")):
        c.segment(f(x, 0), f(x, 0) + (0, 0.42), color="ink", width=1.2)
        c.text(f(x, 0) + (0, 0.42), name, pos="above", gap=1, halo=True)
