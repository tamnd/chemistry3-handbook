"""Q1, Chapter 1, fig:col-scale-any. The still picture of the moving figure: a charge of 3 and an electron."""

import math

from _q1 import GREY, PLUS, STRUT, TOTAL, page, tint
from _q1_01 import A0, RY, graph

from chb.figlib import FULL, figure

Z = 3
assert round(A0 / Z, 1) == 17.6 and round(Z * Z * RY) == 122


@figure("q1-01-scale-any-atom", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="Left, the settings: charge 3, one partner with the mass of an electron, a heavy nucleus, and what comes out, 17.6 "
            "picometres and 122 electronvolts. Right, a graph with logarithmic axes, the energy against the size. Atoms lie on "
            "lines that fall: positronium, hydrogen, the ions, and far away the atom with a muon.")
def scale_any(c):
    page(c, FULL, 2.6)
    for k, (a, b) in enumerate((("charge", "3"), ("light partner", "1 $m_{\\rm e}$"), ("nucleus", "7 u"), ("size", "17.6 pm"), ("energy", "122 eV"))):
        y = 5.6 - 0.95 * k
        out = k > 2
        c.text((0.2, y), STRUT + a, pos="right", gap=0, color=PLUS if out else "ink")
        c.text((4.6, y), STRUT + b, pos="left", gap=0, color=PLUS if out else "ink")
        c.segment((0.2, y - 0.45), (4.6, y - 0.45), color=tint(GREY, 0.6), width=0.5)
    f = graph(c, (-1, 2.5), (0, 4), (6.7, 1.25, 12.9, 5.6), (), (), "size in pm", "energy in eV")
    for x, t in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
        c.segment(f(x, 0), f(x, 4), color=tint(GREY, 0.7), width=0.4)
        c.text(f(x, 0), t, pos="below", gap=4, size="footnotesize")
    for y, t in ((0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10 000")):
        c.segment(f(-1, y), f(2.5, y), color=tint(GREY, 0.7), width=0.4)
        c.text(f(-1, y), t, pos="left", gap=4, size="footnotesize")
    line = [(math.log10(A0 / z), math.log10(z * z * RY)) for z in (1, 18)]
    c.segment(f(*line[0]), f(*line[1]), color=GREY, width=1.1)
    for z, mu, name, colour, pos in ((1, 0.5, "positronium", TOTAL, "below"), (1, 1, "H", TOTAL, "above right"), (3, 1, "Li$^{2+}$", PLUS, "above right"), (18, 1, "Ar$^{17+}$", TOTAL, "above right"), (1, 185.8, "proton, muon", TOTAL, "below right")):
        q = f(math.log10(A0 / z / mu), math.log10(z * z * RY * mu))
        c.points([q], color=colour, r=2.8)
        c.text(q, name, pos=pos, gap=4, size="footnotesize", color=colour)
