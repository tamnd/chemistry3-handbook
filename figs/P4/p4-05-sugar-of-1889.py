"""P4, Chapter 5, fig:war-sugar-of-1889. The eight sets of 1889 as lines of ln k against 1/T, shifted so that all are seen."""

from _p4 import STRUT
from _p4_05 import FULL, INK, LINE, SETS, SLOPES, ZERO, Line, dots, frame, kelvin_top, page, text

from chb.figlib import figure

H = 3.6
# name: the height of the middle in the drawing, and where the words stand
PLACE = {"iron and chlorate": (1.65, "start"), "ester and lye": (3.9, "start"), "sugar, Urech": (6.6, "end"), "sugar, Spohr": (18.2, "start"),
         "methyl iodide": (19.3, "end"), "chloroacetic acid": (6.3, "below"), "chloroacetate": (13.1, "below"), "dibromosuccinic acid": (12.7, "top")}


@figure("p4-05-sugar-of-1889", size=(FULL, H), kind="graph",
        alt="Eight straight lines of points that fall to the right, the logarithm of a rate constant against 1000 over T, each with its slope "
            "in kilojoules per mole: iron and chlorate 64, ester and lye 47, sugar 107 and 106, methyl iodide 83, chloroacetic acid 111, "
            "chloroacetate 107, dibromosuccinic acid 85.")
def eight(c):
    page(c, FULL, H)
    f = frame(c, (2.4, 3.75), (0, 23.5), (0.35, 0.95, 10.9, 7.9))
    f.axes("1000/T", "", r"\mathrm{K^{-1}}", "", xticks=(2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6), yticks=(), over=0.2, grid=False)
    kelvin_top(c, f, (130, 100, 75, 50, 25, 0))
    text(c, *f(2.42, 22.3), r"$\ln k$, shifted", pos="right", gap=0)
    for (name, t, k), e in zip(SETS, SLOPES, strict=True):
        s = Line(t, k)
        up, where = PLACE[name]
        y, x = s.y - s.ym + up, 1000 * s.x
        a, b = x.min(), x.max()
        ya, yb = (float(s.ln(q / 1000)) - s.ym + up for q in (a, b))
        c.segment(f(a, ya), f(b, yb), color=LINE, width=1.0)
        dots(c, f, x, y, INK, 1.3)
        words = f"{name} {STRUT}$\\mathbf{{{e}}}$"
        p, pos = {"start": ((a, ya), "left"), "end": ((b, yb), "right"), "top": ((a, ya + 0.3), "right"), "below": ((2.42, up - 3.2), "right")}[where]
        text(c, *f(*p), words, pos=pos, gap=5, size="footnotesize")
