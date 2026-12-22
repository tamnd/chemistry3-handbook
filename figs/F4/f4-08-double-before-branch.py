"""F4, Chapter 8, fig:chn-double-first. 5-Methylhex-2-ene, numbered from both ends."""

from _f4_chain import MARK, MINUS, cross, hook, numbers, page, path, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/2e-5-methylhex-2-ene.yaml")
DOUBLE = next({b.a + 1, b.b + 1} for b in MOL.bonds if b.order == 2)
WAY = path(MOL, 1, 6)
assert MOL.formula == "C7H14" and len(WAY) == 6


def places(way):
    """The number of the double bond and of the branch when the chain is counted this way."""
    branch, = (k for k, a in enumerate(way, 1) for m in MOL.neighbours(a) if m not in way)
    return min(way.index(n) + 1 for n in DOUBLE), branch


assert places(WAY) == (2, 5) and places(WAY[::-1]) == (4, 2)


@figure("f4-08-double-before-branch", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="One skeleton with a chain of six, a double bond and a methyl branch, numbered twice. From the end near the double bond the double bond "
            "starts at 2 and the branch sits at 5, with a tick. From the other end the branch sits at 2 and the double bond starts at 4, with a cross.")
def double_before_branch(c):
    page(c, FULL, 1.95)
    for way, x, mark, colour in ((WAY, 3.4, hook, MARK), (WAY[::-1], 10.0, cross, MINUS)):
        d = skeleton(c, MOL, (x, 3.2), bond=0.95)
        numbers(c, d, way)
        two, side = places(way)
        mark(c, x - 2.6, 1.1, colour=colour)
        c.text((x - 2.1, 1.35), rf"\strut double bond at {two}", pos="right", gap=0, color=colour)
        c.text((x - 2.1, 0.85), rf"\strut branch at {side}", pos="right", gap=0, color="mutedtext")
