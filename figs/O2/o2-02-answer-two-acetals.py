"""O2, Chapter 2, fig:add-answer-rings. The two ring acetals of glycerol with acetone. A dot is a carbon atom: orange from acetone, blue from glycerol."""

from _o2_02 import FULL, NEW, OLD, both, card, figure, page, ring, say, sk

H = 2.6


@figure("o2-02-answer-two-acetals", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: a ring of five with two oxygen atoms and a CH2OH group beside one of them. Right: a ring of six with two oxygen atoms and an OH group on the carbon atom in the middle. The three "
            "carbon atoms of acetone are orange in both, and the atoms of glycerol are blue.")
def two_acetals(c):
    page(c, FULL, H)
    for x0, name, words in ((0.05, "acetone-glycerol-five-ring", ("a ring of five, with two hands",)), (6.8, "acetone-glycerol-six-ring", ("a ring of six, with a mirror plane",))):
        card(c, x0, 0.9, x0 + 6.6, 6.5)
        d = sk(c, name, x0 + 3.3, 3.75, bond=0.9, color=NEW)
        for i, s in enumerate(d.mol.atoms):
            if s.symbol == "C":
                c.circle(d.atom(i + 1), 0.11, color=None, fill=OLD if i < 3 else NEW)
        say(c, x0 + 3.3, 0.4, *words)
    say(c, 0.3, 6.1, "acetone", pos="right", colour=OLD)
    say(c, 1.75, 6.1, "glycerol", pos="right", colour=NEW)
