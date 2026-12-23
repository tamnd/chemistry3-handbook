"""Q1, Chapter 7, fig:gue-push-apart. Two levels before and after the mixing, and the true levels of the box with the step."""

from _q1_07 import GAIN, GREY, INK, KINETIC, MOST, STEP, TOTAL, TRUE, frame, page, solve, text

from chb.figlib import figure

H = 2.8
MIX = solve(STEP[:2, :2])[0]
assert [round(e, 2) for e in MIX] == [1.78, 5.22] and MIX[0] > TRUE[0] and MIX[1] > TRUE[1]


@figure("q1-07-two-levels-push-apart", size=(MOST, H), kind="graph",
        alt="Three columns of levels. Left, the two functions: 2 and 5. Middle, the two mixtures: 1.78 and 5.22, pushed apart. Right, the true levels: 1.77 and 5.17, a little under the mixtures.")
def push(c):
    page(c, MOST, H)
    f = frame(c, (0, 3), (1, 6), (1.2, 1.0, 11.6, 6.3))
    f.axes("", "E/E_1", xticks=[], yticks=range(1, 7), over=0.2, grid=False)
    cols = (((2.0, 5.0), "two functions", INK), (tuple(MIX), "their mixtures", GAIN), (tuple(TRUE[:2]), "true levels", TOTAL))
    for i, (es, name, col) in enumerate(cols):
        x = 0.55 + i * 0.98
        text(c, f(x, 0)[0], 0.5, name, INK)
        for k, e in enumerate(es):
            color = (GAIN if k == 0 else KINETIC) if i == 1 else col
            c.segment(f(x - 0.27, e), f(x + 0.27, e), color=color, width=2.4, dash="dashed" if i == 2 else "solid")
            text(c, *f(x, e), f"{e:.3f}" if i else f"{e:.0f}", INK, "below" if k == 0 else "above", gap=4)
    for a, b in zip((2, 5), MIX):
        c.segment(f(0.82, a), f(1.26, b), color=GREY, width=0.9, dash="dotted")
    for a, b in zip(MIX, TRUE):
        c.segment(f(1.80, a), f(2.24, b), color=GREY, width=0.9, dash="dotted")
