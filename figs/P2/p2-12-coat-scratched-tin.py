"""P2, Chapter 12, fig:cor-coat-scratched-tin. A scratch in a coat of tin: the iron gives, the tin stays."""

from _p2_12 import E0, TIN
from _p2_12_coat import scratched

from chb.figlib import WIDE, figure


@figure("p2-12-coat-scratched-tin", size=(WIDE, 2.2), kind="mechanism",
        alt="The same section with a coat of tin. Now iron ions with two plus go into the water in the scratch, and a pit "
            "grows in the iron. The electrons go through the iron into the tin, where oxygen takes them. Rust falls on "
            "both sides of the scratch, and the coat of tin keeps its shape.")
def tin(c):
    assert scratched(c, "Sn", TIN) == "Fe" and E0["Fe"] < E0["Sn"]
    c.text((3.95, -0.28), "tin: whole", pos="right", gap=0)
    c.text((3.95, -1.3), "iron: gives", pos="right", gap=0)
    c.text((3.95, 1.0), "water", pos="right", gap=0, color="muted")
    c.segment((3.85, 1.0), (2.95, 0.7), color="muted", width=0.5)
