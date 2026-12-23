"""P4, Chapter 5, fig:war-hits-against-share. Ten degrees more: the number of meetings and the share of the strong ones."""

from _p4_05 import COLD, WARM, WIDE, ZERO, R, bar, math, page, text

from chb.figlib import figure

H, E = 2.4, 52.9e3
MEET = math.sqrt((35 + ZERO) / (25 + ZERO))
SHARE = [math.exp(-E / R / (t + ZERO)) for t in (25, 35)]
assert f"{MEET:.3f}" == "1.017" and f"{SHARE[1] / SHARE[0]:.2f}" == "2.00" and f"{SHARE[0]:.2e}" == "5.40e-10"


@figure("p4-05-hits-against-share", size=(WIDE, H), kind="graph",
        alt="Two pairs of bars. Number of meetings: 1 at 25 degrees and 1.017 at 35 degrees, almost equal. Share of the strong meetings: 1 and 2.00.")
def pairs(c):
    page(c, WIDE, H)
    y0, h = 1.35, 1.75
    for x, name, r, d in ((2.9, "number of meetings", MEET, 3), (7.8, "share of the strong ones", SHARE[1] / SHARE[0], 2)):
        for dx, v, col, w in ((-0.75, 1.0, COLD, r"25\,°C"), (0.75, r, WARM, r"35\,°C")):
            bar(c, x + dx, y0, 1.15, h * v, col)
            text(c, x + dx, y0 + h * v, "1" if v == 1.0 else f"{v:.{d}f}", col, "above", gap=3)
            text(c, x + dx, y0 - 0.3, w, col, size="footnotesize")
        c.segment((x - 1.7, y0), (x + 1.7, y0), width=0.8)
        text(c, x, 0.4, name)
