"""P1, Chapter 4, fig:nuc-moseley-line. The square root of the frequency of the strongest X-ray line against the place of
the element (moseley1914, Table I), and the line of least squares through the first fourteen points."""

from _p1_04 import K_LINE, NEG, SHIFT, STEP, root, under

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

NAMED = {13: "Al", 20: "Ca", 30: "Zn", 39: "Y", 47: "Ag"}


@figure("p1-04-moseley-line", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The square root of the frequency, from 0 to 25 in units of ten to the eight root hertz, against the place of the "
            "element, from 0 to 50. Twenty-one points. The fourteen from aluminium, 13, to zinc, 30, lie on a straight line "
            "that meets the axis at 0.96. The points from yttrium, 39, to silver, 47, are a little above the line.")
def moseley_line(c):
    pl.plot_frame(c, 0, 50, 0, 25, x="", y="", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 5, 10, 15, 20, 25))
    c.segment((SHIFT, 0), (30, STEP * (30 - SHIFT)), color=NEG, width=1.2)
    c.segment((30, STEP * (30 - SHIFT)), (50, STEP * (50 - SHIFT)), color=NEG, width=0.8, dash="dashed")
    c.points([(z, root(w)) for z, w in K_LINE.items()], color="ink", r=1.9)
    for z, s in NAMED.items():
        c.text((z, root(K_LINE[z])), s, pos="above left", gap=3)
    c.arrow((9.5, 1.5), (SHIFT + 0.4, 0.15), color="muted", width=0.7)
    c.text((9.5, 1.6), "0.96", pos="right", gap=2)
    c.text((27, 8.0), "a step of 0.496", pos="right", gap=2, color=NEG)
    c.text((27, 6.4), "for each place", pos="right", gap=2, color=NEG)
    c.label((0, 25), r"\sqrt{\nu}\ /\ (10^8\,\sqrt{\mathrm{Hz}})", pos="above right", gap=3)
    under(c, 25, 0, "place in the row of elements")
