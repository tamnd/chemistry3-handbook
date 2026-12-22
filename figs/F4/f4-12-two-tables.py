"""F4, Chapter 12, fig:smi-tables. Ethanol as a graph, as a list of atoms and a list of bonds, and as one square table."""

from _f4_12 import COUNT, graph, molecules, page

from chb.figlib import FULL, figure, table

ETHANOL = molecules.structure("structures/ethanol.yaml")
ATOMS = [[str(i + 1), a.symbol] for i, a in enumerate(ETHANOL.atoms)]
BONDS = [[f"{b.a + 1} and {b.b + 1}", {1: "single", 2: "double"}[b.order]] for b in ETHANOL.bonds]
SQUARE = [[str(ETHANOL.bond(i, j).order) if ETHANOL.bond(i, j) else "0" for j in (1, 2, 3)] for i in (1, 2, 3)]
assert SQUARE == [["0", "1", "0"], ["1", "0", "1"], ["0", "1", "0"]]


@figure("f4-12-two-tables", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four pictures of ethanol. A graph of three discs, C, C and O, with the numbers 1, 2 and 3. A list of atoms: 1 C, 2 C, 3 O. A list of bonds: "
            "1 and 2 single, 2 and 3 single. A square table with rows and columns 1 to 3 and the entries 0 1 0, 1 0 1, 0 1 0.")
def two_tables(c):
    page(c, FULL - 0.04, 1.72)
    graph(c, ETHANOL, (1.55, 2.5), bond=1.2, r=0.25, numbers=True)
    table.Table(c, ATOMS, head=["number", "atom"], widths=[1.35, 1.0], at=(3.55, 3.7))
    table.Table(c, BONDS, head=["atoms", "bond"], widths=[1.6, 1.3], at=(6.6, 3.7))
    table.Table(c, SQUARE, head=["1", "2", "3"], left=["1", "2", "3"], widths=[0.75] * 3, at=(10.85, 3.7))
    for x, w in ((1.55, "graph"), (4.7, "atoms"), (8.05, "bonds"), (11.95, "square table")):
        c.text((x, 0.3), rf"\strut {w}", color="mutedtext")
    c.rounded_rect(12.42, 2.12, 13.02, 2.53, 0.08, color=COUNT, width=1.1)
    c.rounded_rect(6.72, 2.1, 9.4, 2.53, 0.08, color=COUNT, width=1.1)
