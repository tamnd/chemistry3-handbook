"""O1, Chapter 12, fig:rad-quiet. Where the single electron is: in a radical RO and in the working part of vitamin E.

The sizes come from the method of Hueckel with the usual numbers for oxygen: the outer O has h = 1 and k = 1, the O in the ether has h = 2 and
k = 0.8. The methyl groups and the second ring of the vitamin are left out, so the ring part here is the 4-methoxyphenoxyl radical."""

import numpy as np
from _o1_12 import RIGHT, WRONG, mol, page, words

from chb.figlib import FULL, figure, models

H = 2.75


def huckel(n, bonds, own):
    m = np.zeros((n, n))
    for a, b, k in bonds:
        m[a, b] = m[b, a] = k
    for a, h in own.items():
        m[a, a] = h
    return np.linalg.eigh(m)


def ring_part():
    """The orbital of the single electron: nine electrons in eight orbitals, so the fifth from the top. The atoms are those of the record."""
    # the record is C O c c c c(O) c c; its first atom, the CH3, takes no part
    pi = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 7}
    bonds = [(1, 2, 0.8), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (5, 7, 1), (7, 8, 1), (8, 2, 1)]
    _, v = huckel(8, [(pi[a], pi[b], k) for a, b, k in bonds], {pi[1]: 2.0, pi[6]: 1.0})
    v = v[:, ::-1][:, 4]
    v = v * np.sign(v[pi[6]])
    return [0.0] + [float(v[pi[i]]) for i in range(1, 9)]


@figure("o1-12-quiet-radical", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two ball models with clouds above and below the atoms. Left, a small radical: one pair of large clouds at its oxygen atom. Right, a ring "
            "with an oxygen atom at each side: smaller clouds at the oxygen atom and at four atoms of the ring, and little ones at the others.")
def quiet(c):
    page(c, FULL, H)
    k = ring_part()
    assert abs(100 * k[6] ** 2 - 33.1) < 0.1
    models.pi_orbital(c, mol("ethoxyl-radical"), [0.0, 0.0, 1.0], turn=12, tilt=66, scale=0.55, at=(3.0, 4.2))
    models.pi_orbital(c, mol("4-methoxyphenoxyl-radical"), k, turn=12, tilt=66, scale=0.72, at=(9.0, 4.2))
    words(c, 2.8, 1.05, "100 \\% at the oxygen atom", WRONG)
    words(c, 8.9, 1.05, "33 \\% at this oxygen atom, 67 \\% spread out", RIGHT)
    c.label((2.8, 0.45), r"\mathrm{a\ radical\ of\ the\ kind\ RO\,{\bullet}}", pos="center", color="mutedtext")
    words(c, 8.9, 0.45, "the ring part of vitamin E", "mutedtext")
