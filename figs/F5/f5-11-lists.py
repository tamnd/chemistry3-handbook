"""F5, Chapter 11, Section 1: two lists for one molecule, and the table of neighbours."""

from _f5_11 import CHOSEN, FINE, GOOD, LOST, PITCH, RAW, STRUT, Graph, code, layout, net, page, pairs, put, tags, tint

from chb.figlib import FULL, figure, molecules, table

ACETONE = Graph("CC(C)=O")
SOLVENT = molecules.structure("structures/acetone.yaml")
assert pairs(ACETONE) == [(1, 2), (2, 3), (2, 4)] and ACETONE.bonds[2][2] == 2


def entries(g, k):
    """The neighbours of an atom, with = before the one at the other end of a double bond."""
    order = {frozenset((a, b)): o for a, b, o in g.bonds}
    return ", ".join(("=" if order[frozenset((k, j))] == 2 else "") + str(j) for j in sorted(g.near(k)))


@figure("f5-11-two-lists-side-by-side", size=(FULL, 2.15), kind="drawing",
        alt="Acetone as three discs of carbon and one of oxygen with the numbers 1 to 4. Beside it the list of atoms: 1 C, 2 C, 3 C, 4 O. On the right the list of bonds: 1 and 2 with order 1, 2 and 3 "
            "with order 1, 2 and 4 with order 2. The three places with atom 2 have a blue ground.")
def two_lists(c):
    page(c, FULL, 2.15)
    at = put(layout(ACETONE, SOLVENT), (2.2, 2.5), 1.2)
    net(c, ACETONE, at, r=0.32, numbers=tags(ACETONE, at), inks={2: CHOSEN})
    c.text((6.4, 5.05), STRUT + "list of atoms", color=RAW)
    c.text((10.95, 5.05), STRUT + "list of bonds", color=RAW)
    table.Table(c, [[str(k), s] for k, s in enumerate(ACETONE.atoms, 1)], head=["number", "symbol"], widths=[1.5, 1.6], height=0.72, at=(4.85, 4.6))
    t = table.Table(c, [[str(a), str(b), str(o)] for a, b, o in ACETONE.bonds], head=["atom", "atom", "order"], widths=[1.75, 1.75, 1.2], height=0.72, at=(8.6, 4.6))
    for k, (a, b, _) in enumerate(ACETONE.bonds):
        t.tint(row=k, col=(a, b).index(2))


@figure("f5-11-neighbours-of-each", size=(0.95 * FULL, 1.95), kind="drawing",
        alt="Acetone with numbered atoms on the left. On the right its table of neighbours: 1 C has 2, 2 C has 1, 3 and =4, 3 C has 2, 4 O has =2. The two entries of the double bond, =4 in row 2 and =2 in "
            "row 4, have a frame. Below stands: six entries for three bonds.")
def neighbours(c):
    w = 0.95 * FULL
    page(c, w, 1.95)
    at = put(layout(ACETONE, SOLVENT), (2.4, 2.6), 1.15)
    net(c, ACETONE, at, r=0.32, numbers=tags(ACETONE, at), colours={2: LOST}, widths={2: 2.2})
    t = table.Table(c, [[f"{k} {s}", entries(ACETONE, k)] for k, s in enumerate(ACETONE.atoms, 1)], head=["atom", "neighbours"], widths=[1.7, 3.0], height=0.72, at=(5.9, 4.7))
    t.frame(row=1, col=1, color=LOST)
    t.frame(row=3, col=1, color=LOST)
    c.text((8.25, 0.45), STRUT + "6 entries for 3 bonds")
    c.text((2.4, 0.45), STRUT + "3 bonds")
    assert sum(len(ACETONE.near(k)) for k in range(1, 5)) == 6


@figure("f5-11-bond-written-twice", size=(FULL, 2.3), kind="drawing",
        alt="Two lines of code append the ends of one bond. Below, the bond between carbon 2 and oxygen 3 of ethanol. A blue arrow goes from the first line to row 2 of a table, where the 3 is written. A green arrow "
            "goes from the second line to row 3, where the 2 is written.")
def twice(c):
    page(c, FULL, 2.3)
    text = ["near[bond.A] = append(near[bond.A], bond.B)", "near[bond.B] = append(near[bond.B], bond.A)"]
    width = 0.36 + len(text[0]) * PITCH
    code(c, 0.1, 5.6, text, width, step=0.62, marks={(0, 0, len(text[0]) - 1): CHOSEN, (1, 0, len(text[1]) - 1): GOOD})
    g = Graph("CCO")
    at = put([(0, 0), (1, 0)], (2.6, 2.3), 1.7)
    c.segment(at[0], at[1], color=RAW, width=2.0)
    net(c, g, [(-9, -9), *at], r=0.34, bonds=0, atoms=0)
    for p, s, n, name, colour in ((at[0], "C", 2, "bond.A", CHOSEN), (at[1], "O", 3, "bond.B", GOOD)):
        c.circle(p, 0.36, fill=tint(colour, 0.85), color=colour, width=1.6)
        c.label(p, rf"\mathrm{{{s}}}\,{n}", pos="center")
        c.text((p[0], p[1] - 0.75), STRUT + name, size=FINE, color=colour)
    c.text((2.6, 0.55), STRUT + "one bond of ethanol")
    t = table.Table(c, [["1 C", "2"], ["2 C", "1, 3"], ["3 O", "2"]], head=["atom", "neighbours"], widths=[1.5, 2.4], height=0.75, at=(9.3, 4.35))
    for row, colour, x in ((1, CHOSEN, 7.6), (2, GOOD, 6.6)):
        t.frame(row=row, col=1, color=colour)
        y = t.center(row, 0)[1]
        c.path([(x, 4.12), (x, y), (9.2, y)], color=colour, width=1.8, arrow="->")
    c.text((8.0, 0.55), STRUT + "the row of A gets B, the row of B gets A", size=FINE)


@figure("f5-11-check-table", size=(0.8 * FULL, 1.75), kind="drawing",
        alt="A table of neighbours. Atom 1, a carbon, has the neighbour 2. Atom 2, a carbon, has 1, 3 with the sign of a double bond, and 4. Atom 3, an oxygen, has 2 with the sign of a double bond. Atom 4, an oxygen, has 2.")
def check(c):
    w = 2.54 * 0.8 * FULL
    page(c, 0.8 * FULL, 1.75)
    g = Graph("CC(=O)O")
    table.Table(c, [[str(k), s, entries(g, k)] for k, s in enumerate(g.atoms, 1)], head=["atom", "symbol", "neighbours"], widths=[1.8, 1.9, 3.2], height=0.75, at=(w / 2 - 3.45, 4.1))
    assert g.formula() == "C2H4O2" and entries(g, 2) == "1, =3, 4"
