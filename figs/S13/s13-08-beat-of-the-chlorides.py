"""S13, Chapter 8, fig:men-beat-of-the-chlorides. The chlorine atoms that go with one atom, from lithium to fluorine."""

from _s13 import page
from _s13_08 import CHLORIDE, LINE, f, mass, pile

from chb.figlib import FULL, figure

COUNT = (1, 2, 3, 4, 3, 2, 1)


@figure("s13-08-beat-of-the-chlorides", size=(FULL, 2.4), kind="graph",
        alt="Seven columns of green balls, one ball for each chlorine atom. Lithium has 1, beryllium 2, boron 3, carbon 4, nitrogen 3, "
            "oxygen 2 and fluorine 1. Under the columns stand the formulas LiCl, BeCl2, BCl3, CCl4, NCl3, OCl2 and FCl and the masses 7, "
            "9.4, 11, 12, 14, 16 and 19.")
def beat(c):
    page(c, FULL, 2.4)
    c.text((0.1, 1.45), "chloride", pos="right", gap=0, size="footnotesize")
    c.text((0.1, 0.45), "mass in 1869", pos="right", gap=0, size="footnotesize")
    c.segment((2.3, 1.95), (13.3, 1.95), color="ink", width=0.8)
    for k, (s, n) in enumerate(zip(LINE[:7], COUNT, strict=True)):
        x = 3.1 + 1.58 * k
        top = pile(c, x, 2.0, n, r=0.42)
        c.label((x, top), str(n), pos="above", gap=3)
        c.label((x, 1.45), f(CHLORIDE[s]), pos="center")
        c.label((x, 0.45), mass(s), pos="center", size="footnotesize")
    c.arrow((2.6, 0.97), (13.2, 0.97), color="muted", width=0.8)
