"""P4, Chapter 6, fig:nev-control-in-numbers. The control of the two steps in three mechanisms."""

from _p4_06 import FORMED, FULL, THREE, USED, frame, page, tint

from chb.figlib import figure

X1 = [k2 / (km + k2) for _, km, k2 in THREE]
assert [round(x, 3) for x in X1] == [0.010, 0.999, 0.5]
WORDS = (("0.010", "0.990"), ("0.999", "0.001"), ("0.50", "0.50"))


@figure("p4-06-control-in-numbers", size=(0.9 * FULL, 2.3), kind="graph",
        alt="Three pairs of bars for the mechanisms P, Q and R. The control of step 1 and step 2: P 0.010 and 0.990, Q 0.999 and 0.001, R 0.50 and 0.50.")
def control(c):
    page(c, 0.9 * FULL, 2.3)
    f = frame(c, (0, 3), (0, 1.15), (1.1, 0.75, 11.6, 5.1))
    f.axes("", "X_i", "", "", xticks=(), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.2)
    for i, x in enumerate(X1):
        for k, (v, col) in enumerate(((x, USED), (1 - x, FORMED))):
            a = i + 0.18 + 0.34 * k
            c.path([f(a, 0), f(a + 0.3, 0), f(a + 0.3, v), f(a, v)], closed=True, color=col, width=0.9, fill=tint(col, 0.55 if k else 0.8))
            c.label(f(a + 0.15, v), WORDS[i][k], pos="above", gap=3, color=col, tick=True)
        c.label((f(i + 0.5, 0)[0], 0.35), "\\mathrm{" + "PQR"[i] + "}", pos="center")
    for x, y, col, words, pale in ((8.1, 5.55, USED, "step 1", 0.8), (10.3, 5.55, FORMED, "step 2", 0.55)):
        c.path([(x - 0.3, y - 0.13), (x - 0.04, y - 0.13), (x - 0.04, y + 0.13), (x - 0.3, y + 0.13)], closed=True, color=col, width=0.9, fill=tint(col, pale))
        c.text((x, y), words, pos="right", gap=2, color=col)
