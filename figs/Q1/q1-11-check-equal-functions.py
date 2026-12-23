"""Q1, Chapter 11, fig:pic-check-equal. Four sets of weights on the four corners."""

from _q1_11 import NARROW, figure, page, sheet, text

H = 1.95
SETS = (("a", (1, 1, 1, 1)), ("b", (0.3, 0.3, 1, 1)), ("c", (-0.3, -0.3, 1, 1)), ("d", (-0.6, -0.6, -2, -2)))
B, D = SETS[1][1], SETS[3][1]
assert all(abs(d + 2 * b) < 1e-12 for b, d in zip(B, D, strict=True))


@figure("q1-11-check-equal-functions", size=(NARROW, H), kind="graph",
        alt="Four sheets with the fields AA at the lower left, BB at the upper right, AB at the upper left and BA at the lower right. a: 1 on all four. b: 0.3 on AA and BB, 1 on AB and BA. c: minus 0.3 on AA and BB, 1 on AB and BA. d: minus 0.6 on AA and BB, minus 2 on AB and BA.")
def sheets(c):
    page(c, NARROW, H)
    s = 2.4
    for i, (name, w) in enumerate(SETS):
        x = 0.65 + i * (s + 0.68)
        sheet(c, x, 1.7, s, w, [f"${v:g}$" for v in w], scale=0.52)
        text(c, x + s / 2, 0.6, f"({name})", size="small", gap=0)
