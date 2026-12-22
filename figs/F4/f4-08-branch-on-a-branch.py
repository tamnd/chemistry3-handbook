"""F4, Chapter 8, fig:chn-branch-on-branch. 5-(2-Methylpropyl)nonane: the branch has numbers of its own."""

from _f4_chain import CHAIN, SIDE, WHERE, along, best_chain, branch_name, branches, dots, name_of, numbers, page
from _f4_tags import word

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/5-2-methylpropyl-nonane.yaml")
MAIN = best_chain(MOL)
(AT, FIRST), = branches(MOL, MAIN)
SECOND = next(m for m in MOL.neighbours(FIRST) if m not in MAIN)
THIRD = min(m for m in MOL.neighbours(SECOND) if m != FIRST)
assert (AT, branch_name(MOL, FIRST, MAIN[AT - 1]), name_of(MOL)) == (5, "2-methylpropyl", "5-(2-methylpropyl)nonane")


@figure("f4-08-branch-on-a-branch", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="A chain of nine carbons with the numbers 1 to 9. On carbon 5 hangs a branch with four carbons. Three of them have numbers of "
            "their own, 1 to 3, in another colour, and the fourth hangs on number 2 of the branch. Below is the name in tags: "
            "5, then in brackets 2-methylpropyl, then nonane.")
def branch_on_a_branch(c):
    page(c, FULL, 2.55)
    d = molecules.skeletal(c, along(MOL), (3.4, 2.9), 0.95, highlight=MAIN)
    if d.atom(MAIN[0])[0] > d.atom(MAIN[-1])[0]:
        raise AssertionError
    numbers(c, d, MAIN, WHERE, gap=0.42)
    way = [FIRST, SECOND, THIRD]
    dots(c, d, way, SIDE, r=0.17)
    for k, n in enumerate(way, 1):
        c.text(d.atom(n), rf"\small \textbf{{{k}}}", color="white")
    word(c, 2.2, 0.85, (("5-", 0.8, WHERE, ""), ("(", 0.4, SIDE, ""), ("2-", 0.75, SIDE, ""), ("methylpropyl", 2.55, SIDE, ""),
                        (")", 0.4, SIDE, ""), ("nonane", 1.7, CHAIN, "the chain")))
    c.text((2.45, 0.55), r"\strut on the chain", color=WHERE)
    c.text((4.6, 0.55), r"\strut on the branch", color=SIDE)
