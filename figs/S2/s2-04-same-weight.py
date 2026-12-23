"""S2, Chapter 4, fig:boa-same-weight. Water and ice on a balance."""

from _s2 import CM, TABLE, Art, box, ground, page, person
from _s2_04 import balance, cups

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-same-weight", size=(FULL, 2.9), kind="drawing",
        alt="The grandfather stands behind a table with a balance on it. On the left pan is a clear cup with water, on the right pan an equal "
            "cup with ice. The ice stands a little higher than the water. The beam is level.")
def same_weight(c):
    page(c, FULL, 2.9)
    ground(c, 0.05, 0.05, 13.41, CM * 2.9 - 0.05)
    person(c, "grandfather", (2.3, 0.7), 0.66, left=(-1.0, 2.0), right=(1.0, 2.0), look=(1.0, -0.6), legs=False)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 2.0, 0.3), TABLE, "#9A6A3A", 1.2)
    balance(Art(c, (8.3, 0.75), 1.75), 0.0, cups, lambda q: cups(q, True), 0.92)
