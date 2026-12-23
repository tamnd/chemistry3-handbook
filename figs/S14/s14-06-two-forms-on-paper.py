"""S14, Chapter 6, fig:shp-two-forms-on-paper. Two flat drawings of dichloromethane."""

from _s14 import page
from _s14_06 import cross

from chb.figlib import WIDE, figure, tint

COLOURS = "real"


@figure("s14-06-two-forms-on-paper", size=(WIDE, 1.62), kind="structure",
        alt="Two sheets of paper, each with a cross of lines and a C in its middle. On the left sheet the two Cl are neighbours, up "
            "and right, with 90 degrees between them. On the right sheet they are up and down, with 180 degrees between them.")
def two_forms(c):
    page(c, WIDE, 1.62)
    for x, ends, words in ((2.75, ("Cl", "Cl", "H", "H"), "neighbours, 90° apart"), (8.05, ("Cl", "H", "Cl", "H"), "across, 180° apart")):
        c.polygon([(x - 1.9, 0.75), (x + 1.9, 0.75), (x + 1.9, 3.55), (x + 1.45, 4.0), (x - 1.9, 4.0)], fill=tint("#E0A33A", 0.93), color="muted", width=0.8)
        c.path([(x + 1.45, 4.0), (x + 1.45, 3.55), (x + 1.9, 3.55)], color="muted", width=0.8)
        cross(c, (x, 2.37), ends, bond=1.12)
        c.text((x, 0.35), words, size="small")
    c.arc((2.75, 2.37), 0.5, 0, 90, color="#0F6868", width=1.4)
    c.arc((8.05, 2.37), 0.5, -90, 90, color="#0F6868", width=1.4)
