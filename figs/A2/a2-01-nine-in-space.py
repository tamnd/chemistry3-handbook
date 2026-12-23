"""A2, Chapter 1, fig:clu-space. The nine molecules as balls and sticks to one scale, the still picture of interactive/nine-in-space. The places
come from the records, computed with rdkit; those of number 4 stand in _a2_01.py."""

import copy

import numpy as np
from _a2 import page
from _a2_01 import ENOL, NAMES, record, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models, molecules

H = 3.4
TURN = {1: (140, 20), 2: (-40, -10), 3: (140, 0), 4: (-40, -20), 5: (0, -10), 6: (130, 0), 7: (150, 50), 8: (-140, -50), 9: (-160, -20)}   # no atom hides another one


@figure("a2-01-nine-in-space", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Nine molecules as balls and sticks to one scale, numbered 1 to 9 as on the wall: propanal, propanone, three with a C=C and an OH, methoxyethene, and three with a "
            "ring: cyclopropanol, oxetane and 2-methyloxirane.")
def nine_in_space(c):
    page(c, FULL, H)
    for n, name in NAMES.items():
        k = n - 1
        x, y = 2.3 + 4.42 * (k % 3), 7.2 - 2.88 * (k // 3)
        mol = molecules.structure(record(n))
        if n == 4:
            mol = copy.copy(mol)
            mol.record = {**mol.record, "space": {"source": "rdkit", "xyz": ENOL}}
        xyz = np.array(mo.solid(mol)[1], float)
        xyz -= (xyz.max(axis=0) + xyz.min(axis=0)) / 2
        turn, tilt = TURN[n]
        models.molecule(c, mol, turn, tilt, 0.5, (x, y + 0.25), xyz=xyz)
        words(c, x, y - 1.15, f"{n}  {name}")
