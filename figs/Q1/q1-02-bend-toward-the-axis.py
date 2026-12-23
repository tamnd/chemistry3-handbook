"""Q1, Chapter 2, fig:box-bend-toward-the-axis. Curves of the equation for E above V and for E below V."""

from _q1_02 import BACK, FULL, GREY, INK, KINETIC, PLUS, frame, math, np, page, text

from chb.figlib import figure

H = 2.5


@figure("q1-02-bend-toward-the-axis", size=(FULL, H), kind="graph",
        alt="Two graphs. Left, E above V: a wave that turns back to the axis at each side, with small arrows toward the axis. Right, E below V: curves that turn away from the axis upward and "
            "downward, with small arrows away from it, and between them one curve that sinks to the axis.")
def bend(c):
    page(c, FULL, H)
    for x0, words in ((0.4, "$E$ above $V$: toward the axis"), (7.1, "$E$ below $V$: away from the axis")):
        text(c, x0 + 2.95, 5.95, words, INK)
        c.path([(x0, 2.85), (x0 + 5.9, 2.85)], color=GREY, width=0.7, layer=BACK)
    f = frame(c, (0, 4 * math.pi), (-1.3, 1.3), (0.4, 0.55, 6.3, 5.15))
    c.path(f.fn(math.sin), color=PLUS, width=2.0)
    for k in range(4):
        x, s = math.pi * (k + 0.5), 1 if k % 2 == 0 else -1
        c.arrow(f(x, s * 0.95), f(x, s * 0.4), color=KINETIC, width=1.2)
    g = frame(c, (0, 3.0), (-1.3, 1.3), (7.1, 0.55, 13.0, 5.15))
    for a, b, dash in ((0.0, 1.0, "solid"), (0.09, 0.91, "solid"), (-0.09, 1.09, "solid")):
        xs = [x for x in np.linspace(0, 3.0, 300) if abs(a * math.exp(x) + b * math.exp(-x)) < 1.3]
        c.path([g(x, a * math.exp(x) + b * math.exp(-x)) for x in xs], color=PLUS if a else INK, width=2.0 if a else 2.6, dash=dash)
    for x, y, s in ((2.45, 1.02, 1), (2.45, -1.02, -1)):
        c.arrow(g(x - 0.28, y - s * 0.45), g(x - 0.28, y + s * 0.1), color=KINETIC, width=1.2)
    text(c, *g(1.3, 0.92), "runs away", PLUS)
    text(c, *g(1.2, -0.62), "runs away", PLUS)
    text(c, *g(2.99, 0.24), "lies down", INK, "left", gap=0)
