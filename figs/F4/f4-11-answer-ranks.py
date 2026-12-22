"""F4, Chapter 11, fig:han-answer-ranks. The eight centres of the first problem with the ranks of their neighbours."""

import numpy as np
from _f4_11 import EIGHT, GOOD, badge, centres, flat, note, page, ranked
from _f4_skel import dots, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
FILES = ("structures/propane-1-2-diol.yaml", "structures/camphor.yaml", "structures/ascorbic-acid.yaml", "structures/naproxen.yaml",
         "structures/aspartame.yaml")


@figure("f4-11-answer-ranks", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Five skeletal formulas with a dot on each of their eight centres and the ranks of the neighbours beside the bonds. The list of the "
            "ranks is in the text of the answer.")
def answer_ranks(c):
    page(c, FULL, 3.6)
    total = 0
    for path, x, y, low in zip(FILES, (1.7, 5.9, 10.4, 3.3, 9.9), (7.2, 7.2, 7.2, 2.6, 2.3), (4.95,) * 3 + (0.4,) * 2, strict=True):
        name, bond, want = EIGHT[path]
        mol = flat(molecules.structure(path))
        found = centres(mol)
        assert found == want, (path, found)
        total += len(found)
        d = skeleton(c, mol, (x, y), bond * (1.6 if name in ("ascorbic acid", "camphor") else 1.3))
        dots(c, d, found, GOOD, 0.12)
        note(c, (x if name != "aspartame" else x - 1.6, low), name)
        for n in found:
            p = np.asarray(d.atom(n), float)
            for r, node in enumerate(ranked(mol, n), 1):
                if node.index is not None:
                    v = np.asarray(d.atom(node.index + 1), float) - p
                    badge(c, p + (0.32 if node.index + 1 in found else 0.5) * v, r, 0.135)
    assert total == 8
