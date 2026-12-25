"""P5, Chapter 6, fig:nmd-summary-map. From atoms to dances, from springs to lines, and the test."""

from _p5 import SHAKE, page
from _p5_ideas import box, link

from chb.figlib import figure


@figure("p5-06-summary-map", size=(5.3, 2.95), kind="map",
        alt="A map with six boxes. The atoms lead by counting to 3 N minus 6 dances. Springs and masses lead by a computer to the lines. The lines lead back to the springs by three formulas. A second isotope, with the same springs and new masses, leads to a forecast, which is compared with new lines. The lines also lead to pairs that push each other, and to names.")
def ideas(c):
    page(c, 5.3, 2.95)
    atoms = box(c, 2.0, 6.5, 3.0, 0.95, "$N$ atoms")
    dances = box(c, 11.0, 6.5, 4.0, 0.95, "$3N-6$ dances")
    link(c, atoms, dances, r"\strut count")
    tables = box(c, 2.0, 4.0, 3.2, 1.3, ["springs $\\mathbf F$", "masses $\\mathbf M$"], strong=True)
    lines = box(c, 11.0, 4.0, 4.0, 1.3, ["the lines", "of the gas"], colour=SHAKE, strong=True)
    link(c, dances, lines, r"\strut light sees some", side=-1)
    c.arrow((3.7, 4.3), (8.9, 4.3), width=1.0)
    c.text((6.3, 4.33), r"\strut a computer", pos="above", size="small", color="mutedtext", gap=1)
    c.arrow((8.9, 3.75), (3.7, 3.75), width=1.0)
    c.text((6.3, 3.72), r"\strut three lines, three springs", pos="below", size="small", color="mutedtext", gap=1)
    test = box(c, 2.6, 1.2, 4.4, 1.3, ["same springs, D for H:", "a forecast"])
    link(c, tables, test, r"\strut test", side=1)
    meet = box(c, 7.5, 1.2, 3.6, 1.3, ["two that meet", "push each other"])
    names = box(c, 11.6, 1.2, 3.1, 1.3, ["names, more", "or less sure"])
    link(c, lines, meet, r"", side=1)
    link(c, lines, names, r"", side=1)
