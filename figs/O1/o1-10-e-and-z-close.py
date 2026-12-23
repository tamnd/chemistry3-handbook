"""O1, Chapter 10, fig:alk-e-and-z. The two but-2-enes from their records, and the shortest way from one group CH3 to the other."""

import numpy as np

from _o1_10 import GREY, HIGH, flat, mol, page, tint, words

from chb.figlib import FULL, figure, models

H, S = 2.2, 1.0


def groups(m):
    """The hydrogens of each group CH3, by the carbon atoms at the two ends of the chain (atoms 1 and 4)."""
    from chb import molecule as mo
    full, _ = mo.solid(m)
    out = []
    for end in (0, 3):
        out.append([j for b in full.bonds for i, j in ((b.a, b.b), (b.b, b.a)) if i == end and full.atoms[j].symbol == "H"])
        assert len(out[-1]) == 3
    return out


@figure("o1-10-e-and-z-close", size=(FULL, H), kind="molecule-3d",
        alt="Two ball models seen from above. In (Z)-but-2-ene both groups CH3 are on the same side, and a short dashed line joins two of their hydrogen "
            "atoms. In (E)-but-2-ene the groups are on opposite sides, and the dashed line is about twice as long.")
def close(c):
    page(c, FULL, H)
    ways = []
    for x, name, show in ((3.4, "2z-but-2-ene", r"(\textit{Z})-but-2-ene"), (10.0, "2e-but-2-ene", r"(\textit{E})-but-2-ene")):
        m = mol(name)
        p = flat(m, 2, 3)
        one, two = groups(m)
        d, i, j = min((float(np.linalg.norm(p[i] - p[j])), i, j) for i in one for j in two)
        ways.append(d)
        up = 1 if p[0][2] < 0 else -1                       # the group of the atom 1 at the top of the page
        q = p * np.array([1, 1, up])
        models.molecule(c, m, 0, 90, S, (x, 2.75), xyz=q)
        a, b = (models._place(q[k], 0, 90, (x, 2.75), S)[0] for k in (i, j))
        c.path([a, b], color=HIGH, width=1.2, dash="dashed")
        words(c, (a[0] + b[0]) / 2 + (0 if name[1] == "z" else 0.75), max(a[1], b[1]) + 0.45 if name[1] == "z" else 3.6, f"{100 * d:.0f} pm", HIGH)
        words(c, x - (0 if name[1] == "z" else 0.9), 0.35, show, GREY)
    assert ways[1] > 1.6 * ways[0], ways
