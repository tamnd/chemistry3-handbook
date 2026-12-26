"""F7, Chapter 12, fig:brk-family. Ten boxes inside the octahedron with their numbers of moves, and a way from each to the next."""

from _f7_12 import DARK, GROUP, TURN, group, page

from chb.figlib import FULL, figure

AT = {"Oh": (6.6, 8.2), "Td": (2.2, 6.55), "D4h": (6.6, 6.1), "D3d": (11.2, 6.0), "D2d": (2.2, 3.85), "D2h": (5.2, 3.85), "C4v": (8.2, 3.85), "D3": (12.2, 3.0), "C3v": (10.2, 3.0), "C2v": (5.2, 0.9)}
LINES = (("Oh", "Td", "colour every", "second face"), ("Oh", "D4h", "pull two", "opposite ligands"), ("Oh", "D3d", "pull two", "opposite faces"), ("Td", "D2d", "press on", "two edges"),
         ("D4h", "D2h", "pull also", "along x"), ("D4h", "C4v", "exchange", "one ligand"), ("D3d", "D3", "twist", ""), ("D3d", "C3v", "exchange", "one face"),
         ("D2d", "C2v", "exchange", "one edge"), ("D2h", "C2v", "exchange", "one ligand"), ("C4v", "C2v", "pull also", "along x"))
SIDE = {("Oh", "Td"): (-0.55, 0.45), ("Oh", "D4h"): (-1.2, 0.02), ("Oh", "D3d"): (0.95, 0.4), ("Td", "D2d"): (-0.95, 0), ("D4h", "D2h"): (-1.05, 0.15), ("D4h", "C4v"): (1.15, 0.15),
        ("D3d", "D3"): (0.6, 0.15), ("D3d", "C3v"): (-1.05, -0.4), ("D2d", "C2v"): (-1.0, -0.2), ("D2h", "C2v"): (-0.82, 0.6), ("C4v", "C2v"): (1.05, -0.25)}


@figure("f7-12-family-tree-of-groups", size=(FULL, 3.55), kind="drawing",
        alt="A tree of ten boxes. On top is Oh with 48 moves. Lines lead down to Td with 24, D4h with 16 and D3d with 12 moves. From Td a line leads to D2d with 8, from D4h to D2h and C4v with 8 each, from D3d to C3v and D3 with 6 each. At the bottom is C2v with 4 moves, below D2d, D2h and C4v. Beside each line stands a way, such as: exchange one ligand.")
def tree(c):
    page(c, FULL, 3.55)
    for a, b, one, two in LINES:
        assert len(GROUP[a]) % len(GROUP[b]) == 0
        (x, y), (u, v) = AT[a], AT[b]
        c.segment((x, y), (u, v), color="#94A3B8", width=1.3)
        dx, dy = SIDE[a, b]
        for k, word in enumerate((one, two)):
            c.text(((x + u) / 2 + dx, (y + v) / 2 + dy + (0.18 - 0.36 * k if two else 0)), word, size="footnotesize", color="mutedtext", tick=True)
    for g, (x, y) in AT.items():
        c.circle((x, y), 0.52, fill="white", color=TURN, width=1.3)
        c.label((x, y + 0.14), group(g), pos="center", size="small")
        c.text((x, y - 0.24), str(len(GROUP[g])), size="footnotesize", color=DARK, tick=True)
