"""T1, Chapter 4, Section 8. fig:rxb-error-moles-stay. Four molecules in, and not four out."""

from _t1 import page, words
from _t1_04 import atoms, card, cross, same, tick

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.9
IN = {"N2": 1, "H2": 3}
same(IN, {"NH3": 2})
assert atoms({"NH3": 4}) == {"N": 4, "H": 12}


@figure("t1-04-error-moles-stay", size=(FULL, H), kind="particles",
        alt="Two panels. In both, one molecule of nitrogen and three of hydrogen go in. Left, four molecules of ammonia come out, and two grey strokes cross them out: they would need 4 atoms of nitrogen, and there are 2. Right, two molecules of ammonia come out, with a tick.")
def way(c):
    page(c, FULL, H)
    r = 0.27
    for x0, n in ((0.15, 4), (6.85, 2)):
        card(c, x0, 0.15, x0 + 6.45, 7.2)
        words(c, x0 + 3.2, 6.75, "4 molecules in, " + ("4 out?" if n == 4 else "2 out"))
        pt.molecule(c, (x0 + 1.0, 5.0), "N2", r=r, turn=90)
        for k in range(3):
            pt.molecule(c, (x0 + 0.55 + 0.6 * k, 3.5), "H2", r=r, turn=90)
        c.arrow((x0 + 2.2, 4.2), (x0 + 3.2, 4.2), width=1.4)
        for k in range(n):
            pt.molecule(c, (x0 + 3.95 + 1.35 * (k % 2), (5.0 if n == 4 else 4.2) - 1.6 * (k // 2)), "NH3", r=r)
        words(c, x0 + 3.2, 1.35, ["they would need", "4 atoms of nitrogen, and there are 2"] if n == 4 else ["2 atoms of nitrogen, 6 of hydrogen,", "in and out"])
    cross(c, 3.4, 2.5, 6.0, 5.8)
    tick(c, 12.95, 4.2, 0.18)
