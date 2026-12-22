"""P2, Chapter 12, fig:cor-ladder-of-protection. Six metals on the ladder, with iron as the line between two groups."""

from _p2_12 import E0

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph


@figure("p2-12-ladder-of-protection", size=(WIDE, 3.2), kind="graph",
        alt="A vertical scale from minus 2.5 volts at the top to plus 0.5 volts at the bottom, with six metals at their "
            "standard potentials. Magnesium minus 2.36, aluminium minus 1.68 and zinc minus 0.76 stand above iron with "
            "minus 0.41. Tin with minus 0.14 and copper with plus 0.34 stand below it.")
def ladder(c):
    f = ph.Frame(c, (0, 1), (0.5, -2.5), box=(0, 0, 3.0, 6.3))
    iron = f(0, E0["Fe"])[1]
    c.path([(0, iron), (3.0, iron), (3.0, 6.3), (0, 6.3)], closed=True, color=None, fill=tint("accent", 0.85), layer=BACK)
    c.arrow((0, 6.4), (0, -0.3), width=0.9)
    for v in (-2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5):
        y = f(0, v)[1]
        c.segment((-0.08, y), (0.08, y), width=0.8)
        c.text((-0.2, y), f"{v:.1f}".replace("-", "−"), pos="left", gap=0, size="footnotesize")
    c.text((-0.2, 6.85), "$E^\\circ$ in V", pos="left", gap=0)
    for m, name in (("Mg", "magnesium"), ("Al", "aluminium"), ("Zn", "zinc"), ("Fe", "iron"), ("Sn", "tin"), ("Cu", "copper")):
        y = f(0, E0[m])[1]
        c.segment((0, y), (3.0, y), color="accent" if m == "Fe" else "ink", width=2.4 if m == "Fe" else 1.2)
        c.text((3.15, y), name, pos="right", gap=0)
        c.text((5.9, y), f"{E0[m]:.2f}".replace("-", "−"), pos="left", gap=0)
    c.text((6.5, f(0, -1.6)[1]), "these give", pos="right", gap=0)
    c.text((6.5, f(0, -1.4)[1]), "before iron does", pos="right", gap=0)
    c.text((6.5, f(0, 0.05)[1]), "iron gives", pos="right", gap=0)
    c.text((6.5, f(0, 0.25)[1]), "before these do", pos="right", gap=0)
