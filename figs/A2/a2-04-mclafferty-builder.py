"""A2, Chapter 4, fig:frg-builder. Which part stays and which leaves after the jump, for four carbonyl compounds."""

from _a2_04 import FULL, GREY, ION, LOST, count, cut, figure, page, put, tex, words

# name, record, atoms of the chain with their numbers, what stays, its formula, what leaves, its formula
ROWS = (("hexanal", "hexanal", {6: 1, 5: 2, 4: 3, 3: 4}, 44, "C2H4O", 56, "C4H8"),
        ("hexan-2-one", "hexan-2-one", {5: 1, 4: 2, 3: 3, 2: 4}, 58, "C3H6O", 42, "C3H6"),
        ("methyl butanoate", "methyl-butanoate", {4: 1, 3: 2, 2: 3, 1: 4}, 74, "C3H6O2", 28, "C2H4"),
        ("2-methylbutanal", "2-methylbutanal", {2: 1, 3: 2, 5: 3, 6: 4}, 58, "C3H6O", 28, "C2H4"))


@figure("a2-04-mclafferty-builder", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Four rows, each with a formula, a dashed cut between carbon 2 and carbon 3, the ion that stays and the alkene that leaves. Hexanal: 44 stays "
            "and C4H8 leaves. Hexan-2-one: 58 stays and C3H6 leaves. Methyl butanoate: 74 stays and C2H4 leaves. 2-Methylbutanal: 58 stays and C2H4 leaves.")
def builder(c):
    page(c, FULL, 3.5)
    for x, t, k in ((1.6, "compound", "ink"), (5.4, "carbon atoms 1 to 4", "ink"), (9.6, "the ion stays", ION), (12.1, "leaves", LOST)):
        words(c, x, 8.45, t, colour=k)
    c.segment((0.1, 8.1), (13.3, 8.1), color=GREY, width=0.8)
    for k, (name, file, chain, stays, ion, leaves, gone) in enumerate(ROWS):
        y = 7.1 - 2.0 * k
        words(c, 1.6, y, name)
        d = put(c, file, 5.4, y - (0.13 if k == 3 else 0), 0.58 if k == 3 else 0.72)
        count(c, d, chain)
        back = {n: a for a, n in chain.items()}
        cut(c, d.atom(back[2]), d.atom(back[3]), 0.42)
        words(c, 9.05, y, tex(ion, "+"), colour=ION)
        words(c, 10.35, y, str(stays), colour=ION, size="large")
        words(c, 11.75, y, tex(gone), colour=LOST)
        words(c, 12.75, y, str(leaves), colour=LOST)
        if k:
            c.segment((0.1, y + 1.0), (13.3, y + 1.0), color="light", width=0.6)
