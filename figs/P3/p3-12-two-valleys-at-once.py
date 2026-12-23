"""P3, Chapter 12, fig:ext-two-valleys-at-once. The Gibbs energy of steam over carbon as a map."""

from _p3_12 import A0, B0, GIBBS, dot, height, land, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
LEVELS = (-21.9, -21.5, -20.5, -19, -17, -14, -10, -5)


@figure("p3-12-two-valleys-at-once", size=(FULL, 3.2), kind="graph",
        alt="A triangular map. The extent of carbon with steam runs to the right from 0 to 1 mol and the extent of CO with steam upwards "
            "to 0.5 mol. Lines of equal height close around one lowest point at 0.75 and 0.13 mol, with a height of minus 22.0 kJ.")
def two_valleys(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 1), (0, 0.55), box=(1.3, 1.0, 10.9, 7.0))
    f.axes("\\xi_1", "\\xi_2", "mol", "mol", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), grid=False)
    land(c, f, LEVELS)
    dot(c, f(A0, B0), r=0.11)
    words(c, f(0.93, 0.36), "lowest point:", pos="right", gap=0)
    c.text(f(0.93, 0.32), "$-22.0$ kJ", pos="right", gap=0, color=GIBBS)
    c.segment(f(0.925, 0.335), f(A0 + 0.012, B0 + 0.012), color="muted", width=0.8)
    words(c, f(0.6, 0.46), "no steam left on this side", pos="right", gap=0, color="mutedtext")
    words(c, f(0.04, 0.33), "no CO left", pos="right", gap=0, color="mutedtext")
    assert round(height(0, 0), 6) == 0
    dot(c, f(0, 0), GIBBS)
