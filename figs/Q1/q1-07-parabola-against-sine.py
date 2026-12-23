"""Q1, Chapter 7, fig:gue-parabola-sine. A parabola on the right function, both normalized, and ten times their difference."""

from _q1_07 import FULL, INK, MINUS, PLUS, TOTAL, area, energy, frame, math, np, page, parabola, psi, text, walls

from chb.figlib import figure

H = 3.1
GUESS = lambda x: math.sqrt(30) * x * (1 - x)
GAP = lambda x: 10 * (GUESS(x) - psi(1, x))
assert abs(sum(GUESS(x) ** 2 for x in np.linspace(0, 1, 20001)) / 20000 - 1) < 1e-6
assert round(energy(parabola), 3) == 1.013 and 0.02 < 1 - GUESS(0.25) / psi(1, 0.25) < 0.04 or 0.02 < GUESS(0.25) / psi(1, 0.25) - 1 < 0.04


@figure("q1-07-parabola-against-sine", size=(FULL, H), kind="graph",
        alt="Above: a parabola as a full line and the right function as a dashed line between two walls. They almost cover each other. Below: ten times their difference. It is positive near both walls and negative in the "
            "middle, where it reaches minus 0.45.")
def both(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (0, 1.5), (1.4, 3.35, 9.6, 7.1))
    f.axes("", r"\phi", xticks=[], yticks=[0, 0.5, 1, 1.5], over=0.2)
    xs = np.linspace(0, 1, 201)
    c.path([f(x, GUESS(x)) for x in xs], color=PLUS, width=1.8)
    c.path([f(x, psi(1, x)) for x in xs], color=TOTAL, width=1.1, dash="dashed")
    walls(c, 1.4, 9.6, 3.35, 7.1, floor=False)
    for y, col, dash, words in ((6.3, PLUS, "solid", "the parabola"), (5.6, TOTAL, "dashed", "the right one")):
        c.segment((10.05, y), (10.75, y), color=col, width=1.6, dash=dash)
        text(c, 10.85, y, words, INK, "right", gap=0)
    g = frame(c, (0, 1), (-0.6, 0.6), (1.4, 0.75, 9.6, 2.75))
    g.axes("x", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-0.5, 0, 0.5], over=0.2)
    c.segment(g(0, 0), g(1, 0), color=INK, width=0.6)
    for a, b in zip(xs, xs[1:]):
        y = GAP((a + b) / 2)
        area(c, g, [(a, 0), (a, y), (b, y), (b, 0)], PLUS if y > 0 else MINUS, 0.75)
    c.path([g(x, GAP(x)) for x in xs], color=INK, width=1.2)
    text(c, 10.05, 1.95, "the difference,", INK, "right", gap=0)
    text(c, 10.05, 1.5, "ten times", INK, "right", gap=0)
