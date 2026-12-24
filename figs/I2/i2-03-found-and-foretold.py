"""I2, Chapter 3, fig:cis-found. What three shapes foretell, and what had been found by 1913."""

from _i2_03 import forms, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb


@figure("i2-03-found-and-foretold", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="A table. For four ligands of one kind and two of another the hexagon foretells 3 forms, the prism 3 and the octahedron 2, and 2 were found, in more "
            "than twenty series with cobalt and again with chromium. For three and three the numbers are 3, 3 and 2, and 2 were found in the one compound "
            "that Werner names.")
def found_and_foretold(c):
    page(c, FULL, 1.75)
    a, b = ([str(forms(key, s)[1][1]) for s in ("hexagon", "prism", "octahedron")] for key in ("MA4B2", "MA3B3"))
    assert a == b == ["3", "3", "2"]
    t = tb.Table(c, [[r"four and two, cobalt", *a, "2, in more than 20 series"], [r"four and two, chromium", *a, "2, the same twins"],
                     [r"three and three", *b, "2, in one compound"]],
                 head=["ligands", "hexagon", "prism", "octahedron", "found by 1913"], height=0.98, widths=[3.7, 1.6, 1.5, 2.1, 4.2],
                 at=(0.12, 4.2), align=["left", "center", "center", "center", "left"])
    t.tint(col=3, color="#0F766E", k=0.88)
    t.tint(col=4, color="#64748B", k=0.88)
