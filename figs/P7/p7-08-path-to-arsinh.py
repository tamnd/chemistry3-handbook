"""P7, Chapter 8, fig:wal-path-to-arsinh. The way of the derivation as a map."""

from _p7 import ANION, CATION, GREY, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-08-path-to-arsinh", size=(FULL, 2.3), kind="drawing",
        alt="A map. Three boxes on the left: potassium at rest, chloride at rest, all charges add to zero. Arrows go from them to one box in the middle: one "
            "equation for u. From there arrows go to two boxes on the right: the voltage, and the two concentrations inside.")
def path(c):
    page(c, FULL, 2.3)
    a = box(c, 2.2, 5.0, 3.7, 0.9, "potassium at rest", CATION)
    b = box(c, 2.2, 3.0, 3.7, 0.9, "chloride at rest", ANION)
    n = box(c, 2.2, 1.0, 3.7, 0.9, "charges add to zero", GREY)
    m = box(c, 7.0, 3.0, 3.5, 1.3, ["one equation", r"$2c\,\sinh u = z_\mathrm{X}c_\mathrm{X}$"], GREY, strong=True)
    for p in (a, b, n):
        link(c, p, m)
    v = box(c, 11.55, 4.2, 3.1, 0.9, "the voltage", "#0F6B5C")
    w = box(c, 11.55, 1.8, 3.1, 1.2, ["both ions", "in the gel"], "#0F6B5C")
    link(c, m, v)
    link(c, m, w)
