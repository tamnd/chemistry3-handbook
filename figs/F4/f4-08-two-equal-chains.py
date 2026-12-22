"""F4, Chapter 8, fig:chn-two-equal. Two chains of five in one molecule: the one with more branches is the parent chain."""

from _f4_chain import MARK, MINUS, along, best_chain, branches, cross, hook, longest, name_of, numbers, page, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/3-ethyl-2-methylpentane.yaml")
GOOD, POOR = [1, 2, 4, 5, 6], [6, 5, 4, 7, 8]
assert best_chain(MOL)[:4] == [1, 2, 4, 5] and all(sorted(w) in [sorted(x) for x in longest(MOL)] for w in (GOOD, POOR))
assert [k for k, _ in branches(MOL, GOOD)] == [2, 3] and [k for k, _ in branches(MOL, POOR)] == [3]
assert name_of(MOL) == "3-ethyl-2-methylpentane"


@figure("f4-08-two-equal-chains", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="One skeleton with eight carbons, drawn twice in the same way. On the left the band covers a chain of five with two branches, at "
            "carbons 2 and 3, and it has a tick. On the right the band covers another chain of five with one branch, at carbon 3, "
            "and it has a cross.")
def two_equal_chains(c):
    page(c, FULL, 1.95)
    mol = along(MOL)
    for chain, x, say, mark, colour in ((GOOD, 3.5, "five carbons, two branches", hook, MARK), (POOR, 10.0, "five carbons, one larger branch", cross, MINUS)):
        d = skeleton(c, mol, (x, 2.9), bond=0.95, highlight=chain)
        numbers(c, d, chain, gap=0.42)
        mark(c, x - 2.9, 0.62, colour=colour)
        c.text((x + 0.1, 0.62), rf"\strut {say}", color=colour)
