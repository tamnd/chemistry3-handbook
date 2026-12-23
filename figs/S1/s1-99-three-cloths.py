"""S1, Back matter, fig:s1-three-cloths. The empty graph for the last test: three cloths, each with an empty box for its name and ten spoons."""

from _s1 import Art, box, page, thing
from _s1_00 import towelling
from _s1_04 import spoons

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-99-three-cloths", size=(FULL, 2.3), kind="graph",
        alt="An empty graph with three rows. Each row has a piece of cloth in its own colour, an empty box for the name of the cloth, and the outlines of ten spoons to colour.")
def three_cloths(c):
    page(c, FULL, 2.3)
    a = Art(c)
    for k, m in enumerate(("cloth", "wool", "towel")):
        y = 3.9 - 1.9 * k
        a.shape(box(0.05, y, 13.4, y + 1.8, 0.2), "#FFFFFF", "#C9B99C", 1.0)
        b = Art(c, (0.95, y + 0.3), 0.75)
        if m == "towel":
            towelling(b, -1.0, 0.0, 1.0, 1.5)
        else:
            thing(b, "swatch", m)
        a.shape(box(2.0, y + 0.4, 5.6, y + 1.4, 0.08), "#FFFFFF", "#8A8F99", 1.3)
        spoons(c, 6.2, y + 0.15, 0, of=10, step=0.76, s=0.37)
