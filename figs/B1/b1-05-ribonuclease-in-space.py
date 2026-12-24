"""B1, Chapter 5, fig:fld-ribonuclease. The path of ribonuclease (7RSA) with its four bridges and the two histidines that cut."""

import numpy as np
from _b1 import STRUT, page
from _b1_05 import BRIDGES, PALE, SULFUR, ribonuclease, tube, turned
from chb.figlib import FULL, figure

COLOURS = "real"
TURN, TILT, SCALE = 120, 0, 0.158
X, Y = 6.75, 3.95
HIS = "#1D4ED8"
# the words, their place, and the side of the words on which the line begins
WORDS = {(58, 110): ("58 and 110", 2.4, 6.35), (65, 72): ("65 and 72", 2.4, 4.95), (26, 84): ("26 and 84", 11.1, 2.55), (40, 95): ("40 and 95", 2.4, 1.6)}
MORE = {119: ("histidine 119", 2.65, 3.75), 12: ("histidine 12", 11.1, 3.75)}


@figure("b1-05-ribonuclease-in-space", size=(FULL, 3.1), kind="molecule-3d",
        alt="The path of ribonuclease as a wound tube, darker where it is near. Four yellow bridges join places 26 and 84, 40 and 95, 58 and 110, and 65 and 72. Two blue rings, histidine 12 and "
            "histidine 119, stand near each other in a cleft on the left side. The amino end is at the top right, the acid end in the middle.")
def draw(c):
    page(c, FULL, 3.1)
    at = ribonuclease()
    ca = np.array([at[k, "CA"] for k in range(1, 125)])
    parts = []

    def on(p):
        a, b, z = turned(p, TURN, TILT)
        return np.array([X + SCALE * a, Y + SCALE * b]), z

    def say(p, words, x, y):
        left = x < X
        c.text((x, y), STRUT + words, pos="left" if left else "right", gap=2)
        c.segment((x + (0.05 if left else -0.05), y), p, color="muted", width=0.7)
    marks = []
    for i, j in BRIDGES:
        way = [at[i, "CA"], at[i, "CB"], at[i, "SG"], at[j, "SG"], at[j, "CB"], at[j, "CA"]]
        assert 1.9 < np.linalg.norm(way[2] - way[3]) < 2.1
        q = [on(p) for p in way]

        def link(q=q):
            c.path([p for p, _ in q], color="white", width=5.4)
            c.path([p for p, _ in q], color=SULFUR, width=4.0)
            c.path([p for p, _ in q], color="#EAB308", width=2.6)
            for k in (2, 3):
                c.circle(q[k][0], 0.15, n=30, fill=PALE, color=SULFUR, width=1.0)
        parts.append((np.mean([z for _, z in q]) + 3, link))
        w = WORDS[i, j]
        marks.append((min((q[2][0], q[3][0]), key=lambda p: abs(p[0] - w[1])), w))
    for n in (12, 119):
        q = {a: on(at[n, a]) for a in ("CA", "CB", "CG", "ND1", "CE1", "NE2", "CD2")}

        def ring(q=q):
            for w, col in ((4.6, "white"), (2.8, HIS)):
                c.path([q["CA"][0], q["CB"][0], q["CG"][0]], color=col, width=w)
                c.path([q[a][0] for a in ("CG", "ND1", "CE1", "NE2", "CD2")], color=col, width=w, closed=True)
        parts.append((np.mean([z for _, z in q.values()]) + 5, ring))
        w = MORE[n]
        marks.append((min((q[a][0] for a in ("CG", "ND1", "CE1", "NE2", "CD2")), key=lambda p: abs(p[0] - w[1])), w))
    tube(c, ca, X, Y, TURN, TILT, SCALE, width=4.2, extra=parts)
    marks.append((on(ca[0])[0], ("amino end, 1", 11.1, 7.1)))
    marks.append((on(ca[123])[0], ("acid end, 124", 10.9, 4.95)))
    for p, (words, x, y) in marks:
        say(p, words, x, y)
