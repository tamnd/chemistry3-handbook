"""P2, Chapter 12, fig:cor-coat-scratched-zinc. A scratch in a coat of zinc: the zinc gives, the iron stays."""

from _p2_12 import E0, ZINC
from _p2_12_coat import scratched

from chb.figlib import WIDE, figure


@figure("p2-12-coat-scratched-zinc", size=(WIDE, 2.2), kind="mechanism",
        alt="A section through iron with a coat of zinc. A scratch goes through the coat down to the iron, and a drop of "
            "water covers it. Zinc ions with two plus go into the water from the edges of the coat. Their electrons go "
            "through the iron into the scratch, where oxygen takes them. The iron keeps its shape.")
def zinc(c):
    assert scratched(c, "Zn", ZINC) == "Zn" and E0["Zn"] < E0["Fe"]
    c.text((3.95, -0.28), "zinc: gives", pos="right", gap=0)
    c.text((3.95, -1.3), "iron: whole", pos="right", gap=0)
    c.text((3.95, 1.0), "water", pos="right", gap=0, color="muted")
    c.segment((3.85, 1.0), (2.95, 0.7), color="muted", width=0.5)
