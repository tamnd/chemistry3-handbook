"""O1, Chapter 10, fig:alk-ring-trans. Cyclohexene and bromine: the pair of trans dibromides, and the cis form that does not appear."""

from _o1_10 import GREY, cross, mid, page, way, words

from chb.figlib import FULL, figure

H = 1.85


@figure("o1-10-ring-gives-trans", size=(FULL, H), kind="structure",
        alt="Cyclohexene, an arrow with Br2, and two trans-1,2-dibromocyclohexanes, mirror images, each with one bromine atom on a wedge and one on dashes. Beside them, "
            "crossed out, the cis form with both bromine atoms on one side.")
def ring(c):
    page(c, FULL, H)
    y = 2.7
    mid(c, "cyclohexene", 0.95, y, bond=0.66)
    x = way(c, 1.95, y, 0.95)
    words(c, x - 0.48, y + 0.33, r"$\mathrm{Br_2}$")
    mid(c, "1-2-dibromocyclohexane-1r2r", 4.6, y, bond=0.66)
    words(c, 6.4, y, "and")
    mid(c, "1-2-dibromocyclohexane-1s2s", 8.2, y, bond=0.66)
    words(c, 6.4, 0.85, r"\textit{trans}, a pair of mirror images", GREY)
    c.segment((10.1, 0.6), (10.1, 4.3), color="light", width=0.6)
    mid(c, "1-2-dibromocyclohexane-cis", 11.85, y, bond=0.66)
    cross(c, 11.85, y, r=0.75, width=1.4)
    words(c, 11.85, 0.85, r"\textit{cis}: not found", GREY)
