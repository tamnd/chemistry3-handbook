"""A1, Chapter 5, fig:abt-lab-ladder. The pH in a cup against the part of the way, before the colours of the cabbage."""

from _a1_05 import INK, STRUT, cabbage, draw, graph, lemon, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-05-lab-lemon-ladder", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The pH against the part of the way from 0 to 120 percent, before a background with the colours of cabbage juice. Two lines climb together from pH 2.3 to 6.6 at 90 percent. Then the line without gas jumps to pH 11, "
            "and the line with 3 mmol/L of gas goes on slowly to 7.")
def ladder(c):
    page(c, FULL, 3.0)
    box = (1.2, 1.15, 11.2, 6.6)
    n = 110
    for i in range(n):
        y0, y1 = (box[1] + (box[3] - box[1]) * k / n for k in (i, min(n, i + 1.2)))
        c.polygon([(box[0], y0), (box[2], y0), (box[2], y1), (box[0], y1)], fill=tint(cabbage(2 + 10 * (i + 0.5) / n), 0.35), color=None)
    f = graph(c, (0, 120), (2, 12), box, range(0, 121, 20), range(2, 13, 2), x="part of the way, in percent", grid=False)
    c.segment(f(90, 2), f(90, 12), color="white", width=1.8, dash="dashed")
    for gas, name, at in ((0.0, "no gas left", 12.0), (3e-3, "3 mmol/L left", 7.1)):
        pts = [(120 * i / 600, lemon(max(1e-6, i / 500), gas)) for i in range(601)]
        draw(c, f, pts, INK, 2.3 if gas == 0 else 1.4)
        c.text(f(121, pts[-1][1]), STRUT + name, pos="right")
    c.text(f(88.5, 10.9), STRUT + "90 percent", pos="left", color="white")
