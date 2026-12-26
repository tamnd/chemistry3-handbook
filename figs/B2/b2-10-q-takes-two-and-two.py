"""B2, Chapter 10, fig:rsp-q-takes-two. The working end of ubiquinone, empty and full."""

from _b2_10 import Q, electron, mol, page, proton, rest, say, tray
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-10-q-takes-two-and-two", size=(FULL, H), kind="structure",
        alt="Left a ring of six carbon atoms with two oxygen atoms on double bonds, across from each other, two OCH3 groups, a CH3 and the letter R. "
            "An arrow with two electrons and two hydrogen ions leads to the full form at the right, with OH in both places and three double bonds in "
            "the ring. Below are an empty square and a square with two blue dots.")
def draw(c):
    page(c, FULL, H)
    for x, name, k in ((2.7, "2-3-dimethoxy-5-6-dimethylbenzoquinone", 0), (10.7, "2-3-dimethoxy-5-6-dimethylhydroquinone", 1)):
        d = mol(c, name, x, 4.35, 0.72)
        rest(c, d, 10)
        tray(c, x - 0.75, 0.95, bool(k), True, 0.36, "")
        say(c, x - 0.25, 0.95, (r"\textbf{Q}, empty", r"$\mathbf{QH_2}$, full")[k], "right")
    c.arrow((5.4, 4.5), (8.0, 4.5), width=1.4)
    c.arrow((8.0, 4.15), (5.4, 4.15), width=1.4)
    electron(c, 6.05, 5.0)
    electron(c, 6.3, 5.0)
    say(c, 6.55, 5.0, "+", "center")
    proton(c, 6.95, 5.0, 0.16)
    proton(c, 7.35, 5.0, 0.16)
    say(c, 6.7, 5.5, r"2 $\mathrm{e^-}$ and 2 $\mathrm{H^+}$")
    say(c, 6.7, 2.6, "R is the long tail:")
    say(c, 6.7, 2.15, "50 carbon atoms")
