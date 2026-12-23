"""E1, Chapter 4, fig:sun-row. The longer the row of alternate double bonds, the longer the wave that the molecule takes."""

from _e1_04 import AMBER, UVB, lines, page, say
from _e1_05 import sketch

from chb.figlib import FULL, figure, molecules

ROW = [(molecules.structure(f), n, w) for f, n, w in (("structures/ethene.yaml", 1, 171), ("structures/buta-1-3-diene.yaml", 2, 217), ("structures/3e-hexa-1-3-5-triene.yaml", 3, 258))]
CAROTENE = molecules.structure("structures/beta-carotene.yaml")
assert [sum(b.order == 2 for b in m.bonds) for m, _, _ in ROW] == [1, 2, 3] and sum(b.order == 2 for b in CAROTENE.bonds) == 11


@figure("e1-04-longer-row-longer-wave", size=(FULL, 2.6), kind="structure",
        alt="Four molecules under each other. One double bond takes light of 171 nm, two take 217 nm, three take 258 nm. Beta-carotene from carrots has eleven in a row and takes blue light.")
def row(c):
    page(c, FULL, 2.6)
    say(c, 3.6, 6.25, "the molecule", "mutedtext")
    say(c, 8.45, 6.25, "double bonds in a row", "mutedtext")
    say(c, 12.0, 6.25, "takes most light", "mutedtext")
    for k, (mol, n, w) in enumerate(ROW):
        y = 5.35 - 1.15 * k
        sketch(c, mol, (3.6, y), 0.6, UVB, 1.4)
        c.segment((0.3, y - 0.57), (13.2, y - 0.57), color="light", width=0.6)
        say(c, 8.45, y, str(n))
        say(c, 12.0, y, f"at {w} nm")
    sketch(c, CAROTENE, (3.6, 1.45), 0.345, AMBER, 1.2)
    say(c, 3.6, 0.4, "beta-carotene, from carrots", AMBER)
    say(c, 8.45, 1.45, "11")
    lines(c, 12.0, 1.65, ("blue light, so the", "carrot is orange"))
