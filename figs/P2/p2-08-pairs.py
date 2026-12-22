"""P2, Chapter 8, fig:pro-pairs. Six acids, each with the base that is left when one proton is gone."""

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

ROWS = ((("hydrogen-chloride", None, 2), ("chloride", ())), (("oxonium", None, 2), ("water", None)),
        (("ethanoic-acid", (4,), 5), ("ethanoate", ())), (("ammonium", None, 2), ("ammonia", None)),
        (("hydrogencarbonate", (1,), 5), ("carbonate", ())), (("water", None, 2), ("hydroxide", None)))


@figure("p2-08-pairs", size=(FULL, 3.55), kind="structure",
        alt="Six pairs of Lewis structures. In each pair the acid is on the left and the base on the right, with one "
            "marked H atom less and one charge less: hydrogen chloride and chloride; oxonium and water; ethanoic acid "
            "and ethanoate; ammonium and ammonia; hydrogencarbonate and carbonate; water and hydroxide.")
def pairs(c):
    c.fixed = 1.0
    for k, ((acid, h, mark), (base, h2)) in enumerate(ROWS):
        x, y = 7.1 * (k % 2), -3.0 * (k // 2)
        gone = 3.15 if k % 2 == 0 else 2.6             # where the arrow starts
        a, b = (molecules.structure(f"structures/{n}.yaml") for n in (acid, base))
        assert a.charge == b.charge + 1 and a.counts["H"] == b.counts.get("H", 0) + 1
        for mol, hs, lit, mid in ((a, h, (mark,), x), (b, h2, (), x + gone + 0.9)):
            d = molecules._place(c, mid, y, lambda cc, p, mol=mol, hs=hs, lit=lit:
                                 molecules.lewis(cc, mol, at=p, h=hs, highlight=lit))
            c.text((max((d.box[0] + d.box[2]) / 2, x + 0.7), y - 1.42), mol.name + "\\strut", color="muted")
        molecules.reaction_arrow(c, (x + gone, y), "->", 0.7)
        c.label((x + gone + 0.35, y), ch.tex("H+"), pos="below", gap=3, color="accent")
