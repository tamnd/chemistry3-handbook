"""B1, Chapter 6, fig:hbn-haem-flat. The haem of the first chain of 2DN1 from the side of the oxygen, with all atoms but hydrogen."""

import numpy as np
from _b1 import page
from _b1_06 import BLUE, BRIGHT, IRON, atoms, haem_frame, words
from chb.figlib import FULL, figure

COLOURS = "real"
H = 3.0
K = 0.49                        # cm for 1 Å
MID, A, B, UP = haem_frame("2DN1", "A")
HAEM = {a: p for _, _, a, p in atoms("near-iron", "2DN1", "A", "HEM")}
D = HAEM["CGA"] + HAEM["CGD"] - 2 * MID                     # the two short arms point down
D = np.array([np.dot(D, A), np.dot(D, B)])
D /= np.linalg.norm(D)
FLAT = {a: K * np.array([D[1] * np.dot(p - MID, A) - D[0] * np.dot(p - MID, B), -D[0] * np.dot(p - MID, A) - D[1] * np.dot(p - MID, B)]) for a, p in HAEM.items()}
assert len(HAEM) == 43


@figure("b1-06-haem-flat", size=(FULL, H), kind="structure",
        alt="The haem from above. An iron atom in the middle with four nitrogen atoms round it. Each nitrogen belongs to a small ring with five corners, and four bridges join the four small rings to a large flat one. Two short arms at the lower side end in two oxygen atoms each and have a negative charge.")
def f(c):
    page(c, FULL, H)
    m = np.array([5.0, 4.2])
    names = list(HAEM)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            d = np.linalg.norm(HAEM[a] - HAEM[b])
            if d < (2.2 if "FE" in (a, b) else 1.75):
                c.segment(m + FLAT[a], m + FLAT[b], color="#B45309" if "FE" in (a, b) else "ink", width=1.1 if "FE" in (a, b) else 1.9)
    for a in names:
        if a[0] == "N":
            c.circle(m + FLAT[a], 0.21, fill=BLUE, color="white", width=0.6)
            c.label(m + FLAT[a], r"\mathrm{N}", pos="center", color="white")
        elif a[0] == "O":
            c.circle(m + FLAT[a], 0.2, fill=BRIGHT, color="white", width=0.6)
            c.label(m + FLAT[a], r"\mathrm{O}", pos="center", color="white")
    c.circle(m, 0.33, fill=IRON, color="white", width=0.6)
    c.label(m, r"\mathrm{Fe}", pos="center", color="white")
    for a in ("CGA", "CGD"):
        ends = [FLAT[o] for o in names if o[0] == "O" and np.linalg.norm(HAEM[o] - HAEM[a]) < 1.6]
        q = m + np.array([max(e[0] for e in ends) + 0.42, np.mean([e[1] for e in ends])])
        c.segment(q - [0.11, 0], q + [0.11, 0], color=BRIGHT, width=1.3)
    x = 9.6
    c.segment((x, 6.6), (x + K, 6.6), width=1.4)
    words(c, (x + K, 6.6), "1 Å", "right", "ink")
    for y, name, text in ((5.6, "Fe", "iron(II), in the middle"), (4.9, "N", "four nitrogen atoms"), (4.2, "C", "corners: carbon")):
        words(c, (x, y), text, "right", {"Fe": IRON, "N": BLUE, "C": "ink"}[name], gap=0)
    words(c, (x, 1.2), "two arms with a minus", "right", BRIGHT, gap=0)
