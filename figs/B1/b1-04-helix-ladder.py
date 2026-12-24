"""B1, Chapter 4, fig:pep-ladder. The hydrogen bonds of an α helix on a chain that is laid out flat."""

from _b1 import STRUT, page
from _b1_04 import ladder
from chb.figlib import FULL, figure


@figure("b1-04-helix-ladder", size=(FULL, 1.95), kind="drawing",
        alt="Twelve residues in a row with numbers. Each has an H and an O above it. Dotted arcs go from the O of 1 to the H of 5, from 2 to 6, and so on to the arc "
            "from 8 to 12, eight arcs in all. The H of residues 1 to 4 and the O of residues 9 to 12 have a yellow spot, because they have no "
            "partner.")
def draw(c):
    page(c, FULL, 1.95)
    bonds = [(i, i + 4) for i in range(1, 9)]
    ladder(c, 12, 0.95, 1.2, 1.05, bonds, open_ends=True, high=1.9)
    c.text((0.35, 0.4), STRUT + "amino end", pos="right", color="mutedtext", gap=0)
    c.text((13.1, 0.4), STRUT + "acid end", pos="left", color="mutedtext", gap=0)
    c.circle((4.3, 0.42), 0.16, n=36, fill="#FEF08A", color=None)
    c.text((4.45, 0.4), STRUT + "without a partner in the helix", pos="right", color="mutedtext", gap=3)
