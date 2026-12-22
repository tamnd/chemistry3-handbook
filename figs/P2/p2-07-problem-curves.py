"""P2, Chapter 7, fig:cat-problem-curves. Six substances of a cycle with two steps, computed step by step:
2 + 5 -> 3 + 6 and 1 + 6 -> 4 + 5, where 5 is the catalyst and 6 the intermediate."""

from _p2_07 import IODIDE, MARK, O2, PEROXIDE, RED, YEAST

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ONE, TWO, CAT = 1.30, 1.00, 0.25                       # mmol/L at the start
K1, K2 = 0.80, 0.35                                    # L/(mmol s), chosen
END = 80                                               # s


def course(dt=0.01):
    s = {1: ONE, 2: TWO, 3: 0.0, 4: 0.0, 5: CAT, 6: 0.0}
    out = {n: [(0.0, v)] for n, v in s.items()}
    for i in range(1, int(END / dt) + 1):
        a, b = K1 * s[2] * s[5] * dt, K2 * s[1] * s[6] * dt
        s = {1: s[1] - b, 2: s[2] - a, 3: s[3] + a, 4: s[4] + b, 5: s[5] - a + b, 6: s[6] + a - b}
        if i % 50 == 0:
            for n, v in s.items():
                out[n].append((i * dt, v))
    return out


C = course()
for _i in range(len(C[1])):
    assert abs(C[2][_i][1] + C[3][_i][1] - TWO) < 1e-9 and abs(C[1][_i][1] + C[4][_i][1] - ONE) < 1e-9
    assert abs(C[5][_i][1] + C[6][_i][1] - CAT) < 1e-9 and abs(C[3][_i][1] - C[4][_i][1] - C[6][_i][1]) < 1e-9
assert [round(C[n][-1][1], 2) for n in range(1, 7)] == [0.30, 0.0, 1.0, 1.0, 0.25, 0.0], [C[n][-1][1] for n in range(1, 7)]
LOOKS = {1: (PEROXIDE, "solid"), 2: (RED, "solid"), 3: (O2, "dashed"), 4: (YEAST, "dashed"), 5: (MARK, "solid"), 6: (IODIDE, "dotted")}


@figure("p2-07-problem-curves", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of six concentrations against time. 1 falls from 1.30 to 0.30. 2 falls from 1.00 to zero. 3 rises at once from zero "
            "to 1.00. 4 starts level and rises to 1.00 a little later. 5 starts at 0.25, dips and comes back to 0.25. 6 starts at "
            "zero, rises and falls back to zero.")
def problem_curves(c):
    pl.plot_frame(c, 0, END, 0, 1.4, x="t", y="", xunit="s", xticks=(0, 20, 40, 60, 80), yticks=(0, 0.25, 0.5, 1.0, 1.3))
    for n, (colour, dash) in LOOKS.items():
        c.curve(C[n], color=colour, width=1.5, dash=dash)
    at = {1: (6, "above right"), 2: (4, "below left"), 3: (21, "above left"), 4: (21, "below right"), 5: (70, "below"), 6: (12, "above right")}
    for n, (t, pos) in at.items():
        y = min(C[n], key=lambda p: abs(p[0] - t))[1]
        c.text((t, y), str(n), pos=pos, color=LOOKS[n][0], gap=3)
    c.text((0, 1.4), "mmol/L", pos="above right", gap=5)
