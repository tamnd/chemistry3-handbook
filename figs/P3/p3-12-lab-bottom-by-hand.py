"""P3, Chapter 12, fig:ext-lab-bottom-by-hand. The graph paper with the line and three points of the rope."""

from _p3_12 import BACK, LEFT, RIGHT, RT, dot, page, ph, words, xln

from chb.figlib import FULL, figure

COLOURS = "real"
GRIDC = "#D7DDE5"


@figure("p3-12-lab-bottom-by-hand", size=(FULL, 3.6), kind="graph",
        alt="Graph paper with the share x of B from 0 to 1 and the energy from minus 2 to 5 kJ. A straight line climbs from 0 to 5 kJ. Three dots at 0.1, 0.3 and 0.5 "
            "belong to the rope: minus 0.81, minus 1.51 and minus 1.72 kJ. A box says that the other points and the sum are missing.")
def paper(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (0, 1), (-2, 5), box=(1.2, 0.9, 9.6, 8.25))
    for k in range(21):
        c.segment(f(k / 20, -2), f(k / 20, 5), color=GRIDC, width=0.9 if k % 2 == 0 else 0.4, layer=BACK)
    for k in range(29):
        c.segment(f(0, -2 + k / 4), f(1, -2 + k / 4), color=GRIDC, width=0.9 if k % 4 == 0 else 0.4, layer=BACK)
    f.axes("x", "\\text{energy}", "", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=range(-2, 6), grid=False)
    c.segment(f(0, 0), f(1, 0), width=0.8)
    c.segment(f(0, 0), f(1, 5), color=LEFT, width=1.6)
    c.text(f(1, 5), "$5.00\\,x$", pos="right", color=LEFT, gap=5)
    for x, v in ((0.1, -0.806), (0.3, -1.514), (0.5, -1.718)):
        assert abs(RT * (xln(x) + xln(1 - x)) - v) < 0.0006
        dot(c, f(x, v), RIGHT, r=0.11)
    words(c, f(1, -1.0), "the rope:", pos="right", color=RIGHT, gap=5)
    words(c, f(1, -1.4), "three points", pos="right", color=RIGHT, gap=5)
    words(c, f(1, 2.0), "the sum:", pos="right", gap=5)
    words(c, f(1, 1.6), "your work", pos="right", gap=5)
