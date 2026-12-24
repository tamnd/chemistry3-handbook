"""O3, Chapter 7, fig:ham-check-bend. Four invented plots with meta and para guests, to tell the four cases apart."""

from _o3_07 import FULL, META, PARA, RATE_NAME, SIGMA_NAME, dot, figure, graph, letter, lg, model, page, say


@figure("o3-07-check-up-or-down", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A model: four plots without lines, filled points for meta and open ones for para guests. A: all points on one curve that rises "
            "and then falls. B: all points on one curve that falls and then rises. C: the filled points fall on a straight line, and three "
            "open points at the left stand high above it. D: the points rise on a straight line, and the last one, an open one, stands "
            "high above it.")
def check_up_or_down(c):
    page(c, FULL, 3.5)
    m, p = (-0.16, -0.07, 0.12, 0.37, 0.43, 0.71), (-0.27, -0.17, 0.06, 0.23, 0.54)
    row = lambda x: -lg(10 ** -(2.2 * x + 0.2) + 10 ** -(-2.4 * x + 1.5))
    side = lambda x: lg(10 ** (-2.4 * x - 0.4) + 10 ** (2.0 * x - 1.6))
    plots = (("A", row, {}, m, p), ("B", side, {}, m, p),
             ("C", lambda x: -1.4 * x, {-0.27: 1.35, -0.17: 0.62, 0.06: 0.08}, m, p),
             ("D", lambda x: 1.3 * x, {0.78: 1.75}, m[:-1], (-0.27, -0.17, 0.23, 0.54, 0.78)))
    for k, (t, rule, odd, ms, ps) in enumerate(plots):
        x, y = 1.0 + 6.55 * (k % 2), 5.15 - 4.35 * (k // 2)
        f = graph(c, (x, y, x + 5.4, y + 3.0), (-0.4, 0.9), (-1.2, 2.0), "", RATE_NAME if k == 0 else "", [-0.4, 0, 0.4, 0.8], [-1, 0, 1, 2], yd=0)
        for v in ms:
            dot(c, f, v, rule(v), colour=META, r=0.08)
        for v in ps:
            dot(c, f, v, odd.get(v, rule(v)), colour=PARA, hollow=True, r=0.08)
        letter(c, x + 5.05, y + 3.35, t)
        say(c, x + 2.7, y - 0.68, SIGMA_NAME) if k > 1 else None
    model(c, 13.3, 0.22)
