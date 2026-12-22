"""F4, Chapter 11, fig:han-retinol. Retinol: four double bonds of the chain are E, and the one in the ring has no letter."""

import numpy as np
from _f4_11 import BAD, e_or_z, note, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-11-retinol-e", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="The skeletal formula of retinol: a ring of six with one double bond, and a chain with four double bonds. Each double bond of the "
            "chain has the letter E. The one in the ring has none.")
def retinol(c):
    page(c, FULL, 1.75)
    mol = molecules.structure("structures/retinol.yaml")
    pairs = [(b.a + 1, b.b + 1) for b in mol.bonds if b.order == 2]
    chain = [p for p in pairs if p != (2, 3)]
    assert (2, 3) in pairs and len(chain) == 4 and all(e_or_z(mol, *p) == "E" for p in chain)
    d = skeleton(c, mol, (6.73, 2.45), 0.8)
    for a, b in chain:
        p, q = np.asarray(d.atom(a)), np.asarray(d.atom(b))
        n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
        n = n * np.sign(n[1])
        near = [np.asarray(d.atom(k)) for k in range(1, 22) if k not in (a, b)]
        side = max((1, -1), key=lambda s: min(np.linalg.norm((p + q) / 2 + 0.42 * s * n - r) for r in near))
        c.text((p + q) / 2 + 0.36 * side * n, r"\emph{\textbf{E}}", color=BAD)
    note(c, (6.73, 0.4), "retinol")
