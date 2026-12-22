"""F1, Chapter 8, fig:vec-missing-number. Three models of hydrogen peroxide with the same five numbers."""

import numpy as np
from _f1_08 import SECOND, Stage, between, chain

from chb.figlib import FULL, figure


@figure("f1-08-missing-number", size=(FULL, 1.75), panels=3, kind="molecule-3d",
        alt="Three models of hydrogen peroxide. In all of them the bonds are 1.452 and 0.962 angstrom long and the angles are 100 "
            "degrees. In the first one both hydrogens stand on the same side, 1.79 angstrom apart. In the second one they are twisted, "
            "2.39 apart. In the third one they stand on opposite sides, 2.60 apart.")
def missing_number(a, b, c):
    for panel, angle, far, words in ((a, 1e-9, "1.79", "the first"), (b, 113.7, "2.39", "the second"), (c, 180, "2.60", "the third")):
        p = chain(angle)
        assert f"{np.linalg.norm(p[0] - p[3]):.2f}" == far
        assert round(between(p[0] - p[1], p[2] - p[1]), 1) == 100.0 and round(float(np.linalg.norm(p[0] - p[1])), 3) == 0.962
        half = np.radians(angle / 2)                       # each front hydrogen stands at the same place: turn the whole chain
        turn = np.array([[1, 0, 0], [0, np.cos(half), np.sin(half)], [0, -np.sin(half), np.cos(half)]])
        p = [turn @ q for q in p]
        s = Stage(panel, turn=30, tilt=20, scale=1.25)
        for k in range(3):
            s.line(p[k], p[k + 1], color="ink", width=2.4)
        for q, sym, r in zip(p, "HOOH", (0.24, 0.32, 0.32, 0.24), strict=True):
            s.ball(q, sym, r, lift=0.3)
        s.arrow(p[0], p[3], start=0.27, end=0.27, color=SECOND, width=1.2, both=True)
        s.show()
        share = 0.5 if angle < 120 else 0.25
        m = (1 - share) * np.array(s.at(p[0])) + share * np.array(s.at(p[3]))
        panel.text(tuple(m), far, pos="above" if angle < 90 else "right" if angle < 120 else "left", gap=6, color=SECOND)
        panel.caption = words
        panel.view(-1.95, 1.75, -1.6, 1.6)
