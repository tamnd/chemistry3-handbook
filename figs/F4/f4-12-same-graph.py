"""F4, Chapter 12, fig:smi-same-graph. Ibuprofen drawn in two ways, with the same numbers and so with the same two lists."""

import numpy as np
from _f4_12 import graph, molecules, page

from chb.figlib import FULL, figure

IBUPROFEN = molecules.structure("structures/ibuprofen.yaml")
assert IBUPROFEN.smiles == "CC(C)Cc1ccc(C(C)C(=O)O)cc1"


def fold(mol, xy, a, b):
    """The drawing with the part behind the bond from a to b turned over, as a bond in a chain lets it."""
    seen, todo = {a, b}, [b]
    while todo:
        for j in mol.neighbours(todo.pop()):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    p = xy[a - 1]
    d = (xy[b - 1] - p) / np.hypot(*(xy[b - 1] - p))
    out = xy.copy()
    for i in seen - {a}:
        v = xy[i - 1] - p
        out[i - 1] = p + 2 * (v @ d) * d - v
    return out


FIRST = np.asarray(IBUPROFEN.xy, float)
SECOND = fold(IBUPROFEN, fold(IBUPROFEN, FIRST, 5, 4), 8, 9)
near = [np.hypot(*(SECOND[i] - SECOND[j])) for i in range(15) for j in range(i)]
assert min(near) > 0.9                       # no two atoms on one place


@figure("f4-12-same-graph", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Two drawings of ibuprofen as numbered discs and lines, 15 atoms each. The ring in the middle is the same. In the second drawing the "
            "whole picture is turned, the short chain at one side points the other way and the acid group at the other side too. Each number "
            "has the same neighbours in both.")
def same_graph(c):
    page(c, FULL, 1.8)
    graph(c, IBUPROFEN, (3.3, 2.25), bond=0.84, r=0.19, numbers=True)
    graph(c, IBUPROFEN, (10.05, 2.25), bond=0.84, r=0.19, numbers=True, at=SECOND, turn=-30)
