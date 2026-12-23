"""Q1, Chapter 7, fig:gue-error-square. A tenth of a wrong state in the curve, and the error of the energy on logarithmic scales."""

from _q1_07 import FULL, GREY, INK, KINETIC, PLUS, POTENTIAL, frame, math, np, page, psi, text, walls

from chb.figlib import figure

H = 3.2
ERROR = lambda j, e: e * e / (1 + e * e) * (j * j - 1)
LINES = ((2, PLUS, "solid"), (3, POTENTIAL, "dashed"), (10, KINETIC, "dash dot"))
assert round(math.log10(ERROR(2, 0.03) / ERROR(2, 0.003)), 2) == 2.0


@figure("q1-07-error-and-its-square", size=(FULL, H), kind="graph",
        alt="Left: three boxes with the right function as a grey dashed line and a curve with a tenth of state 2, 3 or 10 added. The first leans to the left, the second is flatter, the third has small ripples. Right: three "
            "parallel lines on logarithmic scales, the error of the energy against the error of the curve, each with the slope 2.")
def square(c):
    page(c, FULL, H)
    xs = np.linspace(0, 1, 301)
    for i, (j, col, _) in enumerate(LINES):
        y = 5.45 - i * 2.3
        f = frame(c, (0, 1), (0, 1.6), (0.4, y, 4.0, y + 1.75))
        c.path([f(x, psi(1, x)) for x in xs], color=GREY, width=1.2, dash="dashed")
        c.path([f(x, (psi(1, x) + 0.1 * psi(j, x)) / math.sqrt(1.01)) for x in xs], color=col, width=1.6)
        walls(c, 0.4, 4.0, y, y + 1.85)
        text(c, 2.2, y + 0.45, f"with state {j}", INK)
    g = frame(c, (-2, -0.5), (-4, 1), (6.9, 1.1, 12.1, 7.1))
    g.axes(r"\epsilon", r"(E - E_1)/E_1", xticks=[-2, -1.5, -1, -0.5], xticklabels=["0.01", "0.03", "0.1", "0.3"], yticks=[-4, -3, -2, -1, 0, 1],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1", "10"], over=0.25)
    for j, col, dash in LINES:
        c.path([g(e, math.log10(ERROR(j, 10 ** e))) for e in np.linspace(-2, -0.5, 60)], color=col, width=1.7, dash=dash)
        c.point(g(-1, math.log10(ERROR(j, 0.1))), color=col, r=2.3)
    text(c, *g(-1.4, -0.55), "state 10", KINETIC, "left", gap=2)
    text(c, *g(-0.93, -1.0), "3", POTENTIAL, "above left", gap=5)
    text(c, *g(-0.93, -1.6), "2", PLUS, "below right", gap=3)
