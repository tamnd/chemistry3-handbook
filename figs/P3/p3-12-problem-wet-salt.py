"""P3, Chapter 12, fig:ext-problem-wet-salt. The humidity over copper sulfate against its water."""

from _p3_12 import LEFT, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = ((0, 1, 0.04, "0.04 \\%"), (1, 3, 22, "22 \\%"), (3, 5, 33, "33 \\%"))


@figure("p3-12-problem-wet-salt", size=(FULL, 2.8), kind="graph",
        alt="A staircase. The humidity is 0.04 percent from no water to one water for each copper sulfate, 22 percent from one to three, and "
            "33 percent from three to five.")
def staircase(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 6), (0, 40), box=(1.5, 1.0, 9.7, 6.2))
    f.axes("\\text{water for one }\\mathrm{CuSO_4}", "\\text{humidity}", "", "\\%", xticks=range(7), yticks=(0, 10, 20, 30, 40))
    path = []
    for a, b, h, name in STEPS:
        path += [f(a, h), f(b, h)]
        words(c, f((a + b) / 2, h), name, pos="above", color=LEFT, gap=4)
    path.append(f(5, 40))
    c.path(path, color=LEFT, width=2.0)
