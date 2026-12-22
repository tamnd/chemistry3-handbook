"""F1, Chapter 2, fig:lgs-chapter-map. One idea in the middle, equal steps are equal factors, and six places where chemistry uses it."""

import math

from _f1_02 import BLUE, GREEN, RED, VIOLET, arc, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-chapter-map", size=(FULL, 3.3), kind="drawing",
        alt="In the middle a ruler from 1 to 1,000 with three equal arcs, each a factor of ten. Around it are six small pictures: a row of three glasses "
            "with fewer and fewer dots, the scale of pH, two glasses that each stop half of the light, a curve that halves again and again, "
            "a straight line of ln y against the time, and an energy that sets a constant K.")
def chapter_map(c):
    y = 6.3
    at = ruler(c, 6.0, y, 3.0, 0, 3, color=GREEN, names=("1", "10", "100", r"1{,}000"))
    for k in range(3):
        arc(c, at(10 ** k) + 0.1, at(10 ** (k + 1)) - 0.1, y + 0.25, 0.75)
        c.label(((at(10 ** k) + at(10 ** (k + 1))) / 2, y + 1.0), r"\times 10", pos="above", gap=2, color=RED, size="footnotesize")
    c.text((10.5, 4.3), "equal steps are equal factors", pos="center")
    # above: dilution, pH, dark glass
    for i in range(3):                                                      # three beakers
        x = 0.4 + 1.5 * i
        c.path([(x, 11.6), (x, 10.2), (x + 1.0, 10.2), (x + 1.0, 11.6)], color=BLUE, width=1.1)
        c.segment((x, 11.1), (x + 1.0, 11.1), color=BLUE, width=0.8)
        for j in range((9, 3, 1)[i]):
            c.circle((x + 0.2 + 0.3 * (j % 3), 10.4 + 0.25 * (j // 3)), 0.06, color=BLUE, fill=BLUE)
    c.text((2.4, 9.3), "a row of dilutions", pos="center")
    ruler(c, 8.1, 11.0, 0.8, 0, 6, color=GREEN, minor=False, names=("2", "3", "4", "5", "6", "7", "8"))
    c.text((10.5, 9.3), "pH and pK", pos="center")
    for k, n in enumerate((4, 2, 1)):                                       # light through two glasses
        for j in range(n):
            v = 11.0 + 0.28 * (j - (n - 1) / 2)
            c.segment((16.4 + 1.55 * k, v), (17.55 + 1.55 * k, v), color=RED, width=1.0)
    for k in range(2):
        c.polygon([(17.65 + 1.55 * k, 10.2), (17.85 + 1.55 * k, 10.2), (17.85 + 1.55 * k, 11.8), (17.65 + 1.55 * k, 11.8)], color=VIOLET, width=1.0)
    c.text((18.5, 9.3), "absorbance", pos="center")
    # below: energy, half-life, straight line
    for x, h in ((0.6, 2.9), (3.0, 1.5)):
        c.segment((x, h), (x + 1.7, h), color=BLUE, width=1.8)
    c.arrow((2.65, 2.9), (2.65, 1.5), color=RED, width=1.1)
    c.label((3.0, 2.45), r"\Delta G^\circ", pos="right", gap=2, color=RED)
    c.text((2.4, 0), "an energy and its K", pos="center")
    f = ph.Frame(c, (0, 4.2), (0, 1.1), box=(8.4, 1.0, 12.6, 3.3))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.2)
    c.curve(f.fn(lambda t: 2 ** -t, 0, 4.1), color=GREEN, width=1.6)
    for k in range(1, 4):
        c.segment(f(k, 0), f(k, 2 ** -k), color="muted", width=0.7)
    c.points([f(k, 2 ** -k) for k in range(4)], color=RED, r=2.4)
    c.text((10.5, 0), "half-lives", pos="center")
    g = ph.Frame(c, (0, 4.2), (-3.2, 0.3), box=(16.4, 1.0, 20.4, 3.3))
    g.axes("t", r"\ln y", "", "", xticks=(), yticks=(), over=0.2)
    c.points([g(k * 0.6, -math.log(2) * k * 0.6 + d) for k, d in enumerate((0.1, -0.12, 0.05, 0.1, -0.08, -0.05, 0.08))], color=BLUE, r=2.2)
    c.segment(g(0, 0), g(4.0, -4.0 * math.log(2)), color=GREEN, width=1.3)
    c.text((18.5, 0), "straight lines", pos="center")
