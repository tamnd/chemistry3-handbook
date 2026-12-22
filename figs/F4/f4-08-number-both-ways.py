"""F4, Chapter 8, fig:chn-both-ways. 2,2,4-Trimethylpentane numbered from the left and from the right. The moving figure is
interactive/locant-chooser."""

from _f4_chain import MARK, MINUS, along, best_chain, branches, cross, hook, name_of, numbers, page, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/2-2-4-trimethylpentane.yaml")
CHAIN = best_chain(MOL)
LEFT, RIGHT = ([k for k, _ in branches(MOL, way)] for way in (CHAIN, CHAIN[::-1]))
assert (LEFT, RIGHT) == ([2, 2, 4], [2, 4, 4]) and name_of(MOL) == "2,2,4-trimethylpentane"


@figure("f4-08-number-both-ways", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="The skeleton of 2,2,4-trimethylpentane twice, in the same position. Numbered from the left, the branches sit at 2, 2 and 4, with a "
            "tick. Numbered from the right, they sit at 2, 4 and 4, with a cross.")
def number_both_ways(c):
    page(c, FULL, 1.85)
    mol = along(MOL)
    for way, x, at, mark, colour in ((CHAIN, 3.4, LEFT, hook, MARK), (CHAIN[::-1], 10.0, RIGHT, cross, MINUS)):
        d = skeleton(c, mol, (x, 2.95), bond=0.95, highlight=way)
        numbers(c, d, way, gap=0.42)
        a, b = d.atom(way[0]), d.atom(way[-1])
        s = 1 if b[0] > a[0] else -1
        c.arrow((a[0] + 0.2 * s, 4.42), (a[0] + 1.7 * s, 4.42), color=colour, width=1.1)
        mark(c, x - 1.7, 0.6, colour=colour)
        c.text((x + 0.1, 0.6), rf"\strut branches at {at[0]}, {at[1]} and {at[2]}", color=colour)
