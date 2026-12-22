"""P2, Chapter 1, fig:eqp-permanganate-peroxide. Two permanganate ions with n peroxides: the count allows every odd n,
and one more fact about the reaction leaves one."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

ALT = ("A graph of the number of oxygen molecules that form against the number of hydrogen peroxide molecules used, for two "
       "permanganate ions. The dots at 1, 3, 5, 7 and 9 peroxides give 3, 4, 5, 6 and 7 oxygen molecules, all balanced. A second, "
       "dashed line, one oxygen from each peroxide, crosses them at 5 and 5.")


def right(n):
    """What forms from two permanganate ions, n molecules of peroxide and six hydrogen ions."""
    return {"Mn^2+": 2, "O2": (n + 5) // 2, "H2O": n + 3}


@figure("p2-01-permanganate-peroxide", size=(FULL, 2.6), aspect="auto", alt=ALT, kind="graph")
def permanganate_peroxide(c):
    f = ph.Frame(c, (0, 11), (0, 8))
    f.axes(ch.tex("H2O2"), ch.tex("O2"), "", "", xticks=range(0, 11), yticks=range(0, 9, 2), over=(0.8, 1.3))
    f.curve(lambda n: (n + 5) / 2, 0, 10.4, color="muted", n=2)
    f.curve(lambda n: n, 0, 8.8, color="accent", n=2, dash="dashed")
    for n in (1, 3, 5, 7, 9):
        ch.conserved({"MnO4-": 2, "H2O2": n, "H+": 6}, right(n))
        f.point(n, right(n)["O2"], color="accent" if n == 5 else "ink", r=3 if n == 5 else 2)
    c.text((8.6, 5.45), "every dot is balanced", pos="right", gap=0)
    c.text((8.95, 8.75), "one O₂ from each H₂O₂", pos="right", gap=0, color="accent")
