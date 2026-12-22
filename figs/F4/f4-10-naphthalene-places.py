"""F4, Chapter 10, fig:rin-naphthalene. The places of naphthalene, of two kinds, and the two alcohols."""

import numpy as np
from _f4_hetero import inside
from _f4_ring import COUNT, MARK, molecule, page, straight
from chb.figlib import FULL, figure, molecules, tint

MOL = molecules.structure("structures/naphthalene.yaml")
PLACE = {"1": 3, "2": 2, "3": 1, "4": 10, "4a": 9, "5": 8, "6": 7, "7": 6, "8": 5, "8a": 4}
ROUND = list(PLACE.values())
assert all(b - 1 in MOL._near(a - 1) for a, b in zip(ROUND, ROUND[1:] + ROUND[:1], strict=True)) and PLACE["4a"] - 1 in MOL._near(PLACE["8a"] - 1)
# the movements of the drawing, as changes of the ten places in their order round the outside
SAME = [{ROUND[k]: ROUND[(s * k + t) % 10] for k in range(10)} for s in (1, -1) for t in range(10)]
SAME = [m for m in SAME if {m[4], m[9]} == {4, 9}]
assert len(SAME) == 4 and {m[PLACE["1"]] for m in SAME} == {PLACE[k] for k in "1458"} and {m[PLACE["2"]] for m in SAME} == {PLACE[k] for k in "2367"}
OLS = [(molecules.structure(f"structures/naphthalen-{k}-ol.yaml"), k) for k in (1, 2)]


@figure("f4-10-naphthalene-places", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Naphthalene with numbers round the outside. 1, 4, 5 and 8 stand in round marks: they are next to a shared atom. 2, 3, 6 and 7 stand in "
            "square marks. The two shared atoms are 4a and 8a. On the right the two alcohols, naphthalen-1-ol and naphthalen-2-ol.")
def naphthalene(c):
    page(c, FULL, 2.3)
    d = molecule(c, straight(MOL, 9, 4, 90, straight(MOL, 9, 4, 90).xy[2][0] < 0), (3.25, 3.05), bond=1.15, around=ROUND)
    for text, n in PLACE.items():
        p = np.asarray(d.atom(n), float)
        if n in (4, 9):                                              # a shared atom: away from the other one
            u = p - np.asarray(d.atom(13 - n), float)
        else:
            u = -np.sum([np.asarray(d.atom(k + 1)) - p for k in MOL._near(n - 1)], axis=0)
        u /= np.hypot(*u)
        if text in "1458":
            c.circle(tuple(p + 0.36 * u), 0.2, n=36, fill=tint(COUNT, 0.8), color=COUNT, width=0.9)
        elif text in "2367":
            (x, y) = p + 0.36 * u
            c.rounded_rect(x - 0.18, y - 0.18, x + 0.18, y + 0.18, 0.02, fill=tint(MARK, 0.8), color=MARK, width=0.9)
        c.label(tuple(p + 0.36 * u), rf"\mathbf{{{text}}}", pos="center", size="scriptsize",
                color=COUNT if text in "1458" else MARK if text in "2367" else "mutedtext")
    c.text((1.95, 0.45), r"\strut next to a shared atom", color=COUNT)
    c.text((5.5, 0.45), r"\strut one further on", color=MARK)
    for (mol, k), x in zip(OLS, (8.4, 11.3), strict=True):
        ring = next(r for r in mol.rings() if 1 in r)
        shared = set(mol.rings()[0]) & set(mol.rings()[1])
        a, b = sorted(shared)
        ends = [m for m in (straight(mol, a + 1, b + 1, 90, f) for f in (False, True)) if m.xy[1][0] > m.xy[a][0]]
        ends += [m for m in (straight(mol, b + 1, a + 1, 90, f) for f in (False, True)) if m.xy[1][0] > m.xy[a][0]]
        m = max(ends, key=lambda m: m.xy[1][1])
        d = molecule(c, m, (x, 3.05), bond=0.68, around=[n + 1 for n in range(1, 11)])
        inside(c, d, {2: str(k)}, [n + 1 for n in ring], COUNT if k == 1 else MARK, d=0.3)
        c.text((x, 1.35), rf"\strut \textbf{{naphthalen-{k}-ol}}", color=COUNT if k == 1 else MARK)
