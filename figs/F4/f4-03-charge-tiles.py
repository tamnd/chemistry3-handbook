"""F4, Chapter 3, fig:sal-charge-tiles. Sodium chloride and calcium chloride as tiles, as long as their charges."""

from _f4_tags import MARK, page
from _f4_tiles import rows, smallest

from chb.figlib import WIDE, figure


@figure("f4-03-charge-tiles", size=(WIDE, 1.45), aspect="auto", kind="particles",
        alt="Two salts as rows of tiles, the positive ions over the negative ones. One sodium tile of length 1 lies "
            "over one chloride tile of length 1: NaCl. One calcium tile of length 2 lies over two chloride tiles of "
            "length 1: CaCl2. In both the two rows have the same length.")
def charge_tiles(c):
    page(c, WIDE, 1.45)
    for x, plus, tex in ((1.7, ("Na", 1), r"\mathrm{NaCl}"), (6.3, ("Ca", 2), r"\mathrm{CaCl_2}")):
        p, q = smallest(plus[1], 1)
        assert (p, q) == (1, plus[1])
        u, v = rows(c, x, 1.55, plus, ("Cl", -1), p, q, unit=1.25, h=0.75)
        assert u == v
        c.segment((u, 1.3), (u, 3.35), color=MARK, width=1.2, dash="dashed")
        c.segment((x, 1.3), (x, 3.35), color=MARK, width=1.2, dash="dashed")
        c.label(((x + u) / 2, 0.65), tex, pos="center")
    c.text((1.45, 2.75), "plus", pos="left", gap=0, color="muted")
    c.text((1.45, 1.93), "minus", pos="left", gap=0, color="muted")
