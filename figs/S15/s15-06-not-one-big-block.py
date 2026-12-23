"""S15, Chapter 6, fig:lou-not-one-big-block. One N2 and three H2 as four molecules, and wrongly as one block."""

from _s15 import MARK, page
from _s15_06 import cross, fm, mol, tick

from chb.figlib import FULL, figure
from chb.figlib import elements

RED = "#B91C1C"


@figure("s15-06-not-one-big-block", size=(FULL, 1.7), kind="particles",
        alt="Left, right: N2 plus 3 H2 as four molecules apart from each other. Right, wrong: the same eight atoms joined to one long chain.")
def f(c):
    page(c, FULL, 1.7)
    c.rounded_rect(0.3, 0.9, 6.4, 3.3, 0.12, color=MARK, width=1.1)
    c.rounded_rect(7.1, 0.9, 13.2, 3.3, 0.12, color=RED, width=1.1, dash="dashed")
    c.label((3.35, 3.8), fm("N2") + r" + 3\," + fm("H2"), pos="center", size="large")
    for s, x, y, a in (("N2", 1.6, 2.1, 20), ("H2", 3.6, 2.65, -30), ("H2", 5.3, 2.3, 50), ("H2", 3.9, 1.5, 10)):
        mol(c, x, y, s, 0.36, a)
    x = 7.95
    for k, s in enumerate(("N", "N", *"HHHHHH")):
        if k:
            x += 0.56 if k == 1 else 0.49 if k == 2 else 0.42
        elements.atom(c, (x + 0.35, 2.1), s, r=0.36 if s == "N" else 0.26, show="mark")
    tick(c, 1.3, 0.45)
    c.text((1.65, 0.45), "four molecules, apart", pos="right", color=MARK)
    cross(c, 8.2, 0.45)
    c.text((8.55, 0.45), "no such molecule", pos="right", color=RED)
    c.text((10.15, 3.8), "one block")
