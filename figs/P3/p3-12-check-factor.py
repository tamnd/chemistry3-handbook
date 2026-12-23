"""P3, Chapter 12, fig:ext-check-factor. Two reactions on an axis of ln K."""

from _p3_12 import LEFT, RIGHT, dot, page, ph, words

from chb.figlib import WIDE, figure

COLOURS = "real"
A, B = -2, 4
assert round((B - A) * 2.479, 1) == 14.9


@figure("p3-12-check-factor", size=(WIDE, 1.2), kind="graph",
        alt="An axis for ln K from minus 6 to 6. Reaction 1 stands at minus 2 and reaction 2 at plus 4.")
def check_factor(c):
    page(c, WIDE, 1.2)
    f = ph.Frame(c, (-6, 6), (0, 1), box=(0.6, 1.0, 9.5, 2.4))
    c.arrow(f(-6, 0), f(6.3, 0), width=0.9)
    for v in range(-6, 7):
        c.tick(f(v, 0), (0, 1))
        c.label(f(v, 0), f"{v}".replace("-", "−"), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(f(6.3, 0), "$\\ln K$", pos="right", gap=3)
    for v, t, colour in ((A, "reaction 1", LEFT), (B, "reaction 2", RIGHT)):
        dot(c, f(v, 0), colour, r=0.13)
        words(c, f(v, 0), t, pos="above", color=colour, gap=6)
