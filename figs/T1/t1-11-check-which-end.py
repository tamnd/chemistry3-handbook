"""T1, Chapter 11, Section 2, check question. Five rounds of another loop. Where will the curve stop?"""

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import REACT, RED

from chb.figlib import FULL, figure

H = 2.8
X = [0.0]
for _ in range(5):
    X.append(20 + 0.8 * X[-1])
assert [round(v, 1) for v in X] == [0, 20, 36, 48.8, 59.0, 67.2] and abs(20 / (1 - 0.8) - 100) < 1e-9


@figure("t1-11-check-which-end", size=(FULL, H), kind="graph",
        alt="Six points: 0 at round 0, then 20, 36, 48.8, 59.0 and 67.2 mol after rounds 1 to 5. The axis goes on to round 20 and to 140 mol, and the rest is empty but for a question mark.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 12.9, 5.8), (0, 20), (0, 140), (0, 5, 10, 15, 20), (0, 20, 40, 60, 80, 100, 120, 140), "round", "mol", grid=True)
    c.path([at(k, v) for k, v in enumerate(X)], color=REACT, width=1.2, dash="dashed")
    for k, v in enumerate(X):
        c.circle(at(k, v), 0.1, color=REACT, fill=REACT)
        if k:
            words(c, at(k, 0)[0] + 0.12, at(0, v)[1] - 0.27, f"{v:.3g}" if k < 4 else f"{v:.1f}", pos="right", gap=0, colour=REACT)
    words(c, *at(13, 88), "?", colour=RED, size="large")
