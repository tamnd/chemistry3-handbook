"""F7, Chapter 4, fig:mtb-mirror-kinds. The four upright mirrors of xenon tetrafluoride in two pairs."""

import numpy as np
from _f7 import MIRROR, page, plane
from _f7_01 import polar
from _f7_groups import act, mirror, turn

from chb.figlib import FULL, elements, figure, models, molecules

VIEW = (24, 32, 0.82)


@figure("f7-04-mirrors-of-two-kinds", size=(FULL, 2.3), kind="molecule-3d",
        alt="Xenon tetrafluoride four times: in space with two orange planes through the fluorine atoms, and from above with the same planes as broken lines. Then in space with two planes between the fluorine atoms, and from above with these lines.")
def kinds(c):
    page(c, FULL, 2.3)
    mol = molecules.structure("structures/xenon-tetrafluoride.yaml")
    s = 2 ** -0.5
    pairs = (((1, 0, 0), (0, 0, 1)), ((s, 0, s), (s, 0, -s)))
    for normals in pairs:                                                          # a quarter turn stays in the pair
        for n in normals:
            m = act(turn(4, (0, 1, 0)), n)
            assert any(np.allclose(np.abs(np.dot(m, k)), 1) for k in normals)
            f = [act(mirror(n), p) for p in ((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1))]
            assert all(any(np.allclose(p, q) for q in ((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1))) for p in f)
    for k, (normals, name) in enumerate(zip(pairs, (r"\sigma_\mathrm{v}", r"\sigma_\mathrm{d}"), strict=True)):
        v = (*VIEW, (2.0 + 6.75 * k, 3.05))
        parts = [part for n in normals for part in plane(c, n, *v, half=2.15, up=(0, 1, 0))]
        models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], more=parts)
        at = (5.25 + 6.75 * k, 3.05)
        for a in (0, 90):
            c.segment(polar(1.32, a + 45 * k, at), polar(1.32, a + 45 * k + 180, at), color=MIRROR, width=1.4, dash="dashed")
        for a in (0, 90, 180, 270):
            p = polar(0.88, a, at)
            c.segment(at, p, width=1.4)
            elements.atom(c, p, "F", 0.24)
        elements.atom(c, at, "Xe", 0.34)
        c.label((3.6 + 6.75 * k, 0.5), "2" + name, pos="center", color=MIRROR)
    c.segment((6.73, 0.3), (6.73, 5.4), color="light", width=0.8)
