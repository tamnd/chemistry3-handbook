"""F4, Chapter 8, fig:chn-sum-trap. 2,7,8-Trimethyldecane: the first difference and the sum of the numbers do not agree."""

from _f4_chain import MARK, MINUS, along, best_chain, branches, cross, hook, name_of, numbers, page

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/2-7-8-trimethyldecane.yaml")
CHAIN = best_chain(MOL)
ONE, TWO = ([k for k, _ in branches(MOL, way)] for way in (CHAIN, CHAIN[::-1]))
assert (ONE, TWO, sum(ONE), sum(TWO)) == ([2, 7, 8], [3, 4, 9], 17, 16) and name_of(MOL) == "2,7,8-trimethyldecane"


@figure("f4-08-lowest-sum-trap", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A chain of ten with three branches, numbered twice. From the left the branches sit at 2, 7 and 8, the sum is 17, and there is a "
            "tick. From the right they sit at 3, 4 and 9, the sum is 16, and there is a cross.")
def lowest_sum_trap(c):
    page(c, FULL, 2.6)
    mol = along(MOL)
    for way, y, at, mark, colour in ((CHAIN, 4.95, ONE, hook, MARK), (CHAIN[::-1], 1.75, TWO, cross, MINUS)):
        d = molecules.skeletal(c, mol, (0.7, y), 0.85, highlight=way)
        numbers(c, d, way, gap=0.42)
        mark(c, 9.0, y + 0.15, colour=colour)
        c.text((9.5, y + 0.4), rf"\strut {at[0]}, {at[1]}, {at[2]}", pos="right", gap=0, color=colour)
        c.text((9.5, y - 0.15), rf"\strut the sum is {sum(at)}", pos="right", gap=0, color="mutedtext")
