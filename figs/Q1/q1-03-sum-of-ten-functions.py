"""Q1, Chapter 3, fig:ope-sum-of-ten-functions, the still picture of interactive/sum-of-ten-functions: a tent from one, two and ten levels."""

from _q1_03 import GREY, INK, PLUS, W95, graph, hard, line, math, np, page, psi, text

from chb.figlib import figure

H = 2.0
TENT = lambda x: math.sqrt(3) * (2 * x if x < 0.5 else 2 - 2 * x)   # normalized
us = np.linspace(0, 1, 200001)
SHARE = [sum(TENT(u) * psi(j, u) for u in us) * 5e-6 for j in range(1, 20)]
for j in range(1, 20):                                              # by hand: 4 sqrt(6) sin(j pi/2)/(j pi)^2
    assert abs(SHARE[j - 1] - 4 * math.sqrt(6) * math.sin(j * math.pi / 2) / (j * math.pi) ** 2) < 1e-6


def built(n):
    odd = range(1, 2 * n, 2)                                        # levels with an even number have the share zero
    return lambda x: sum(SHARE[j - 1] * psi(j, x) for j in odd)


@figure("q1-03-sum-of-ten-functions", size=(W95, H), kind="graph",
        alt="Three boxes with a thin dashed tent, a straight rise to the middle and a straight fall. The sum of one level is a round hill, lower than the tip and wider at the sides. With two levels the hill is more pointed. "
            "With ten levels the curve lies on the tent, and only the tip is a little round.")
def tent(c):
    page(c, W95, H)
    for i, (n, words) in enumerate(((1, "one level: 1"), (2, "two levels: 1 and 3"), (10, "ten levels: 1, 3, 5 to 19"))):
        x0 = 0.3 + 4.3 * i
        x1 = x0 + 3.62
        base = 1.05
        hard(c, x0, x1, base, 4.65, w=0.12)
        line(c, x0, x1, base)
        c.path(graph(TENT, x0, x1, base, 1.85, 161), color=GREY, width=1.1, dash="dashed")
        c.path(graph(built(n), x0, x1, base, 1.85, 401), color=PLUS, width=1.8)
        text(c, (x0 + x1) / 2, 0.45, words, INK)
