"""O1, Chapter 6, fig:mir-answer-rings. The six forms of dimethylcyclobutane with two methyl groups."""

import dataclasses

import numpy as np
from _o1_06 import OTHER, grey, mid, page, plane, words

from chb import molecule as mole
from chb.figlib import FULL, figure

S = 0.5
CORNER = {"a": (-S, S), "b": (S, S), "c": (S, -S), "d": (-S, -S)}
OUTER = {k: tuple(np.array(v) * (1 + 1 / (2 ** 0.5 * S))) for k, v in CORNER.items()}
# the SMILES, and for each of its atoms the corner of the ring, or the end of a bond that leaves a corner
FORMS = [("1,1", "CC1(C)CCC1", ((-1.36, 0.76), "a", (-0.76, 1.36), "b", "c", "d"), "1,1", "no hand"),
         ("cis12", "C[C@H]1[C@@H](C)CC1", ("A", "a", "b", "B", "c", "d"), r"1,2-\emph{cis}", "no hand"),
         ("trans12", "C[C@H]1[C@H](C)CC1", ("A", "a", "b", "B", "c", "d"), r"1,2-\emph{trans}", "one hand"),
         ("snart12", "C[C@@H]1[C@@H](C)CC1", ("A", "a", "b", "B", "c", "d"), r"1,2-\emph{trans}", "the other hand"),
         ("cis13", "C[C@H]1C[C@@H](C)C1", ("A", "a", "b", "c", "C", "d"), r"1,3-\emph{cis}", "no hand"),
         ("trans13", "C[C@H]1C[C@H](C)C1", ("A", "a", "b", "c", "C", "d"), r"1,3-\emph{trans}", "no hand")]


def ring(smiles, places):
    mol = mole.read(smiles)
    xy = [p if isinstance(p, tuple) else CORNER[p] if p in CORNER else OUTER[p.lower()] for p in places]
    return dataclasses.replace(mol, xy=[tuple(float(v) for v in p) for p in xy])


@figure("o1-06-answer-ring-count", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Six drawings of a ring of four carbon atoms with two methyl groups: 1,1; 1,2-cis; two forms of 1,2-trans, which are mirror images; 1,3-cis and "
            "1,3-trans. Broken lines show a mirror plane in the four forms without a hand.")
def rings(c):
    page(c, FULL, 3.2)
    for k, (_, smiles, places, name, say) in enumerate(FORMS):
        x, y = 2.3 + 4.45 * (k % 3), 6.35 - 4.05 * (k // 3)
        d = mid(c, ring(smiles, places), x, y, 0.9)
        middle = np.mean([d.atom(i + 1) for i, p in enumerate(places) if isinstance(p, str) and p in CORNER], axis=0)
        if say == "no hand":
            u = np.array([0.0, 1.0]) if places[2] == "b" and places[3] == "B" else np.array([-0.71, 0.71])
            plane(c, *(middle - 1.0 * u), *(middle + 1.25 * u))
        words(c, x, y - 1.55, name)
        grey(c, x, y - 2.0, say) if "hand" in say and say == "no hand" else words(c, x, y - 2.0, say, OTHER)
    c.fixed = 0
