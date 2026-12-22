"""F1, Chapter 8, fig:vec-second-ring. An oxygen of ice, its four neighbours and the twelve neighbours of these."""

import itertools

import numpy as np
from _f1_08 import FIRST, OXYGEN, SUM, Stage, place

from chb.figlib import WIDE, figure

SITES = [(1 / 3, 2 / 3, 0.0618), (2 / 3, 1 / 3, 0.5618), (2 / 3, 1 / 3, 0.9382), (1 / 3, 2 / 3, 0.4382)]
HERE = place(OXYGEN)
ALL = [place(np.add(p, t)) - HERE for p in SITES for t in itertools.product(range(-2, 3), repeat=3)]
NEXT = [p for p in ALL if 0.1 < np.linalg.norm(p) < 2.8]
SECOND = [p for p in ALL if 2.8 < np.linalg.norm(p) < 4.55]
assert len(NEXT) == 4 and len(SECOND) == 12
assert sorted({f"{np.linalg.norm(p):.2f}" for p in SECOND}) == ["4.50", "4.51"]
assert min(np.linalg.norm(p) for p in ALL if np.linalg.norm(p) > 4.55).round(2) == 4.58


@figure("f1-08-second-ring", size=(WIDE, 3.3), kind="molecule-3d",
        alt="An oxygen atom in the middle, green. Lines go to four blue oxygen atoms around it, and from each of these to three more, twelve in all.")
def second_ring(c):
    s = Stage(c, turn=24, tilt=16, scale=0.82)
    for p in NEXT:
        s.line((0, 0, 0), p, color=SUM, width=2.4)
        s.parts.append((s.depth(p) + 0.3, lambda p=p: c.circle(s.at(p), 0.2, fill=FIRST, color="ink", width=0.8)))
        for q in SECOND:
            if np.linalg.norm(q - p) < 2.8:
                s.line(p, q, color="muted", width=1.5)
    for q in SECOND:
        s.parts.append((s.depth(q) + 0.3, lambda q=q: c.circle(s.at(q), 0.17, fill="white", color="ink", width=1.0)))
    s.parts.append((0.3, lambda: c.circle((0, 0), 0.24, fill=SUM, color="ink", width=0.8)))
    s.show()
