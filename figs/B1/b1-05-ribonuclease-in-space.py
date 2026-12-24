"""B1, Chapter 5, fig:fld-ribonuclease. The path of ribonuclease (7RSA) with its four bridges and the two histidines that cut."""

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_05 import BRIDGES, PALE, SULFUR, ribonuclease, tube
from chb.figlib import FULL, figure

COLOURS = "real"
TURN, TILT, SCALE = 60, 20, 0.152
HIS = "#1D4ED8"
RING = (("CB", "CG"), ("CG", "ND1"), ("ND1", "CE1"), ("CE1", "NE2"), ("NE2", "CD2"), ("CD2", "CG"))


@figure("b1-05-ribonuclease-in-space", size=(FULL, 3.1), kind="molecule-3d",
        alt="The path of ribonuclease as a wound tube, darker where it is near. Four yellow bridges join places 26 and 84, 40 and 95, 58 and 110, and 65 and 72. Two blue rings, histidine 12 and "
            "histidine 119, stand opposite each other in a cleft.")
def draw(c):
    page(c, FULL, 3.1)
    at = ribonuclease()
    ca = np.array([at[k, "CA"] for k in range(1, 125)])
    x, y = 6.3, 3.95
    parts, tags = [], []

    def on(p):
        from _b1_05 import turned
        a, b, z = turned(p, TURN, TILT)
        return np.array([x + SCALE * a, y + SCALE * b]), z
    for i, j in BRIDGES:
        way = [at[i, "CA"], at[i, "CB"], at[i, "SG"], at[j, "SG"], at[j, "CB"], at[j, "CA"]]
        assert 1.9 < np.linalg.norm(way[2] - way[3]) < 2.1
        q = [on(p) for p in way]

        def link(q=q):
            c.path([p for p, _ in q], color="white", width=5.0)
            c.path([p for p, _ in q], color=SULFUR, width=3.6)
            c.path([p for p, _ in q], color="#EAB308", width=2.4)
            for k in (2, 3):
                c.circle(q[k][0], 0.13, n=30, fill=PALE, color=SULFUR, width=1.0)
        parts.append((np.mean([z for _, z in q]), link))
        tags.append((q[0][0], str(i)))
        tags.append((q[5][0], str(j)))
    for n in (12, 119):
        q = {a: on(at[n, a]) for a in ("CA", "CB", "CG", "ND1", "CE1", "NE2", "CD2")}

        def ring(q=q):
            for w, col in ((4.4, "white"), (2.6, HIS)):
                c.path([q["CA"][0], q["CB"][0], q["CG"][0]], color=col, width=w)
                c.path([q[a][0] for a in ("CG", "ND1", "CE1", "NE2", "CD2")], color=col, width=w, closed=True)
        parts.append((np.mean([z for _, z in q.values()]) + 3, ring))
        tags.append((q["NE2"][0], f"His {n}"))
    tube(c, ca, x, y, TURN, TILT, SCALE, width=4.2, extra=parts)
    print([(t, np.round(p, 2)) for p, t in tags]) if False else None
    for p, t in tags:
        c.text(p, STRUT + t, color="ink")
    assert PROTEIN
