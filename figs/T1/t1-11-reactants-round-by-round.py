"""T1, Chapter 11, Section 2. The reactants in the recycle for 20 rounds from an empty loop, with the step of each round."""

from _t1 import page, tint, words
from _t1_05 import plot
from _t1_11 import END, REACT, RED, rounds

from chb.figlib import FULL, figure

H = 3.05
R = [v[0] for v in rounds(20)]
STEP = [b - a for a, b in zip(R, R[1:])]
assert [round(v, 1) for v in STEP[:3]] == [77.2, 60.2, 47.0] and all(abs(b / a - 0.78) < 1e-9 for a, b in zip(STEP, STEP[1:]))


@figure("t1-11-reactants-round-by-round", size=(FULL, H), kind="graph",
        alt="A bar for each of 20 rounds, the reactants that come back in mol. The bars are 77.2, 137.5, 184.4, 221.1, 249.7 and so on up to 348.6. The upper part of each bar is what this round has added: 77.2, 60.2, 47.0, 36.6 and always less. A dashed line stands at 351 mol.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 12.9, 6.4), (0, 21), (0, 400), (1, 5, 10, 15, 20), (0, 100, 200, 300, 400), "round", "come back, mol")
    for k in range(1, 21):
        for lo, hi, col, sh in ((0, R[k - 1], REACT, 0.7), (R[k - 1], R[k], RED, 0.35)):
            if hi > lo:
                (x0, y0), (x1, y1) = at(k - 0.36, lo), at(k + 0.36, hi)
                c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=col, width=0.7, fill=tint(col, sh))
    c.segment(at(0, END[0]), at(21, END[0]), color="muted", width=1.1, dash="dashed")
    words(c, at(19.2, 0)[0], at(0, 374)[1], "end: 351 mol", colour="mutedtext")
    for k in (1, 2, 3):
        words(c, at(k, 0)[0] - (0.2 if k > 1 else 0.06), at(0, R[k])[1] + 0.28, f"+{STEP[k - 1]:.1f}", colour=RED)
    words(c, at(4.6, 0)[0], at(0, 374)[1], "orange: what this round has added", colour=RED)
