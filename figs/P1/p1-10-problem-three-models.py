"""P1, Chapter 10, fig:lew-problem-three-models. Ball models of three molecules, without letters and without bonds."""

import numpy as np

from chb.figlib import FULL, figure
from chb.figlib import elements as el

R = {"H": 0.3, "C": 0.45, "N": 0.44, "O": 0.42}


def way(deg, d):
    return d * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])


C, N, O = np.zeros(2), way(0, 0.62), way(0, 0.72)
MODELS = {
    "1": [("C", C - O / 2), ("C", O / 2)] + [("H", s * O / 2 + way(90 - s * a, 0.6)) for s in (1, -1) for a in (30, 150)],
    "2": [("N", N), ("C", C), ("H", way(180, 0.6))],
    "3": [("O", -O / 2), ("O", O / 2), ("H", -O / 2 + way(105, 0.56)), ("H", O / 2 + way(-75, 0.56))],
}
assert ["".join(sorted(s for s, _ in v)) for v in MODELS.values()] == ["CCHHHH", "CHN", "HHOO"]


@figure("p1-10-problem-three-models", size=(FULL, 1.05), kind="molecule-3d",
        alt="Three ball models with the numbers 1, 2 and 3, in which the balls touch. Model 1 has two dark grey balls in the middle and "
            "two white ones at each of them. Model 2 is a straight row: white, dark grey, blue. Model 3 has two red balls in the middle "
            "and a white one at each of them.")
def three_models(c):
    c.fixed = 1.0
    for x, (name, balls) in zip((2.0, 6.7, 11.4), MODELS.items(), strict=True):
        for s, p in sorted(balls, key=lambda b: b[0] != "H"):
            el.atom(c, p + (x, 0), s, r=R[s], show="none")
        c.text((x - 1.7, 0), name, pos="center")
