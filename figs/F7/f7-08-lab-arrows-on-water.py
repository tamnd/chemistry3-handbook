"""F7, Chapter 8, fig:wig-lab. The clay model on its sheet before and after the half turn."""

import numpy as np
from _f7 import TURN, page
from _f7_05 import WATER as MOVES
from _f7_08 import DARK, PAPER, X, Y, Z, from_edge, spot3

from chb.figlib import FULL, figure

MODEL = {"O": (0, 0, 1.15), "H1": (0, -0.95, 0), "H2": (0, 0.95, 0)}
FEET = {"O": ("#F0B9A8", 0.36), "H1": ("#F6E3B4", 0.29), "H2": ("#F6E3B4", 0.29)}


@figure("f7-08-lab-arrows-on-water", size=(FULL, 2.7), kind="drawing",
        alt="A model of clay and straws stands like a tent on a sheet of paper, before and after the half turn. The large ball for oxygen is at the top. Before, the foot H1 stands on place 1 on the left and H2 on place 2 on the right. After, H2 stands on place 1 and H1 on place 2. Each ball has three paper arrows. After the half turn the arrows x point away from the reader and the arrows y to the left, and the arrows z still point up.")
def lab(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("E", "C2")):
        m, v = MOVES[name], (20, 24, 1.5, (3.3 + 6.9 * k, 2.35))
        sheet = [spot3(p, v)[0] for p in ((1.15, -1.85, -0.2), (1.15, 1.85, -0.2), (-0.95, 1.85, -0.2), (-0.95, -1.85, -0.2))]
        c.path(sheet, closed=True, color=DARK, fill=PAPER, width=1.0)
        c.segment(spot3((0, -1.8, -0.2), v)[0], spot3((0, 1.8, -0.2), v)[0], color="muted", width=0.8)
        for y, word in ((-0.95, "1"), (0.95, "2")):
            c.text(spot3((0.75, 0.62 * y, -0.2), v)[0], word)
        at = {a: spot3(m @ np.array(p), v)[0] for a, p in MODEL.items()}
        for a in ("H1", "H2"):
            c.segment(at["O"], at[a], color="#94A3B8", width=5.0)
        parts = []
        for a, p in MODEL.items():
            q = m @ np.array(p)
            _, z = spot3(q, v)
            fill, r = FEET[a]
            parts.append((z, lambda a=a, r=r, fill=fill: c.circle(at[a], r, color=DARK, fill=fill, width=1.1)))
            parts.append((z + 5, lambda a=a: c.text(at[a], a, size="small")))
            for color, way in zip((X, Y, Z), np.eye(3), strict=True):
                (b, w) = spot3(q + 0.62 * (m @ way), v)
                start, b = from_edge(at[a], b, 0.8 * r)
                parts.append((z + (0.02 if w > z - 0.02 else -0.02), lambda start=start, b=b, color=color: c.arrow(start, b, color=color, width=2.6)))
                if a == "O":
                    end = from_edge(b, (2 * b[0] - start[0], 2 * b[1] - start[1]), 0.24)[0]
                    word = "xyz"[int(np.argmax(way))]
                    parts.append((99, lambda end=end, word=word, color=color: c.label(end, word, pos="center", size="small", color=color)))
        for _, draw in sorted(parts, key=lambda part: part[0]):
            draw()
        c.text((v[3][0], 0.4), ("before", "after the half turn")[k], tick=True)
    c.arrow((6.2, 3.2), (7.4, 3.2), color=TURN, width=1.5)
    c.label((6.8, 3.6), "C_2", pos="center", color=TURN)
    assert np.allclose(MOVES["C2"] @ np.array(MODEL["H1"]), MODEL["H2"])
