"""T4, Chapter 10, fig:ole-problem-new-oxide. The cost of ethene and of its way round against the share that reacts, for two kinds of silver."""

from _t4_10 import FULL, GOOD, WRONG, dot, figure, graph, math, page, says, words

H = 3.2
SILVER = {"old silver": (0.90, 1.0, WRONG), "new silver": (0.92, 0.5, GOOD)}


def cost(x, s0, a, p=1000.0, q=20.0):
    return 0.637 / (s0 - a * x) * (p + q / x)


def best(s0, a, p=1000.0, q=20.0):
    return (-a * q + math.sqrt(a * a * q * q + a * p * q * s0)) / (a * p)


assert [(round(best(s, a), 3), round(cost(best(s, a), s, a))) for s, a, _ in SILVER.values()] == [(0.116, 953), (0.173, 853)]


@figure("t4-10-problem-new-oxide", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves of the cost against the share that reacts in one pass, from 4 to 30 percent. Both fall first and then rise. The old silver has its lowest point at about "
            "0.12 with 953 dollars. The new silver lies lower everywhere and is flat, with its lowest point near 0.17.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.5, 1.35, 11.0, 7.0), (0, 0.3), (800, 1150), [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30], [800, 850, 900, 950, 1000, 1050, 1100, 1150], "share that reacts in one pass", "dollars for one tonne of ethylene oxide")
    for name, (s0, a, ink) in SILVER.items():
        pts = [(k / 1000, cost(k / 1000, s0, a)) for k in range(30, 301)]
        c.path([g(x, v) for x, v in pts if v <= 1150], color=ink, width=2.0)
        dot(c, *g(best(s0, a), cost(best(s0, a), s0, a)), kind="invented", colour=ink)
        words(c, 11.2, g(0.3, cost(0.3, s0, a))[1], name, pos="right", colour=ink)
    says(c, 13.2, 0.3, "invented numbers")
