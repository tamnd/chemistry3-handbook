"""F1, Chapter 8, fig:vec-half-hydrogens. The four half-filled places of H around an oxygen of ice, and one way to fill them."""

import numpy as np
from _f1_08 import NEAR, OXYGEN, Stage, place

from chb.figlib import FULL, figure

HERE = place(OXYGEN)
WAYS = [place(p) - HERE for p in NEAR]
OWN = [place(p) - HERE for p in ((0.437, 0.563, 0.028), (0.126, 0.563, 0.028), (0.437, 0.874, 0.028), (1 / 3, 2 / 3, 0.198))]
assert [f"{np.linalg.norm(p):.3f}" for p in OWN] == ["0.846", "0.846", "0.846", "1.001"]
assert all(min(np.linalg.norm(h / np.linalg.norm(h) - w / np.linalg.norm(w)) for w in WAYS) < 0.05 for h in OWN)
FILLED = (0, 3)


@figure("f1-08-half-hydrogens", size=(FULL, 2.7), panels=2, kind="molecule-3d",
        alt="Left: an oxygen atom with four others around it. On each line there are two small half circles, one near each end. "
            "Right: the same five oxygen atoms with one hydrogen on each line, two of them close to the middle atom.")
def half_hydrogens(left, right):
    for c in (left, right):
        s = Stage(c, turn=38, tilt=14, scale=1.0)
        for k, (w, h) in enumerate(zip(WAYS, OWN, strict=True)):
            s.line((0, 0, 0), w, color="muted", width=1.2, dash="dashed")
            s.ball(w, "O", 0.3, lift=0.3)
            other = w - h                                  # the place of the neighbour on the same line
            places = (h, other) if c is left else ((h,) if k in FILLED else (other,))
            for p in places:
                if c is right:
                    s.line((0, 0, 0) if k in FILLED else w, p, color="ink", width=2.4)
                s.parts.append((s.depth(p) + 0.6, lambda p=p: c.circle(s.at(p), 0.19, fill="white", color="ink", width=1.0)))
                if c is left:
                    s.parts.append((s.depth(p) + 0.61, lambda p=p: c.polygon(
                        [(s.at(p)[0] + 0.19 * np.cos(t), s.at(p)[1] + 0.19 * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 25)],
                        fill="ink", color="none")))
        s.ball((0, 0, 0), "O", 0.33, lift=0.3)
        s.show()
        c.view(-3.1, 3.1, -1.95, 3.2)
        c.caption = "the file: eight half places" if c is left else "one box: four H"
