"""Q1, Chapter 4, fig:vib-steps-get-smaller. All 15 levels of H2 in its valley, and the ladder of a perfect spring beside them."""

from _q1_04 import GREY, INK, MOLE, MOST, POTENTIAL, TOTAL, con, frame, np, page, rungs, text
from _q1_04h2 import DEEP, H2, valley

from chb.figlib import figure

H = 3.4
W = con("H2", "we")
SAME = [W * (v + 0.5) for v in range(20) if W * (v + 0.5) < DEEP]
assert len(H2) == 15 and len(SAME) == 9


@figure("q1-04-steps-get-smaller", size=(MOST, H), kind="graph",
        alt="Left, the valley of H2 from 40 to 300 picometres with 15 level lines. The gaps shrink from bottom to top, and the last lines lie close under the edge at 458 kilojoules per mole. Right, nine lines with equal gaps: the "
            "ladder of a perfect spring.")
def fifteen(c):
    page(c, MOST, H)
    f = frame(c, (30, 300), (0, 500), (1.15, 0.95, 7.7, 7.6))
    f.axes("R", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(100, 200, 300), yticks=(0, 100, 200, 300, 400, 500), grid=False, over=(0.15, 0.25))
    xs = np.linspace(36, 300, 1200)
    ys = valley(xs)
    c.path([f(x, y * MOLE) for x, y in zip(xs, ys) if y * MOLE <= 500], color=POTENTIAL, width=1.9)
    c.segment(f(38, DEEP * MOLE), f(300, DEEP * MOLE), color=GREY, width=0.6, dash="dashed")
    for v, e in enumerate(H2):
        inside = xs[ys <= e]
        rungs(c, f(inside[0], 0)[0], f(inside[-1], 0)[0], [f(0, e * MOLE)[1]], width=1.1)
        if v in (0, 1, 2, 3, 5, 8, 14):
            text(c, f(inside[-1], 0)[0], f(0, e * MOLE)[1], str(v), INK, "right", gap=3)
    x0 = 9.0
    for v, e in enumerate(SAME):
        y = f(0, e * MOLE)[1]
        rungs(c, x0, x0 + 2.0, [y], color=GREY, width=1.6)
        text(c, x0 + 2.0, y, str(v), GREY, "right", gap=3)
    c.segment((x0 - 0.2, f(0, DEEP * MOLE)[1]), (x0 + 2.3, f(0, DEEP * MOLE)[1]), color=GREY, width=0.6, dash="dashed")
    text(c, x0 + 1.0, f(0, 484)[1], "perfect spring", GREY)
    text(c, f(215, 0)[0], f(0, 110)[1], "real levels", TOTAL)
