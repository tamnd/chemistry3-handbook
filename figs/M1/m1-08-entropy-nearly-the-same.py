"""M1, Chapter 8, fig:cei-entropy-same. Heat and entropy of growth of four monomers as parts of the values for styrene."""

from _m1_08 import CEILING, FULL, HEAT, HOT, ONE, W, dot, drops, entropies, figure, graph, page, words

S = entropies()
H = {"α-methylstyrene": HEAT["alpha-methylstyrene"][0], "methyl methacrylate": HEAT["methyl methacrylate"][0], "styrene": HEAT["styrene"][-1],
     "isoprene": -S["isoprene"] * (CEILING["isoprene"] + 273.15) / 1000}
assert round(H["isoprene"], 1) == 73.1
ROWS = [(n, H[n] / H["styrene"], S[n.replace("α", "alpha")] / S["styrene"]) for n in H]
assert [(round(a, 2), round(b, 2)) for _, a, b in ROWS] == [(0.53, 1.03), (0.78, 1.15), (1.0, 1.0), (1.05, 0.95)]


@figure("m1-08-entropy-nearly-the-same", size=(FULL, 2.4), kind="graph",
        alt="Four monomers in rows. The heat, as an open mark, goes from 0.53 for alpha-methylstyrene over 0.78 for methyl methacrylate and 1 for styrene to 1.05 for isoprene. The entropy, as a full mark, stays between 0.95 and 1.15.")
def f(c):
    page(c, FULL, 2.4)
    box = (3.7, 1.1, W - 0.5, 5.0)
    g = graph(c, (0.4, 1.25), (0, 4), box, [0.4, 0.6, 0.8, 1.0, 1.2], [], "part of the value for styrene", xl=["0.4", "0.6", "0.8", "1", "1.2"])
    drops(c, g(1, 0), g(1, 4))
    for k, (name, h, s) in enumerate(ROWS):
        y = 3.5 - k
        words(c, 3.5, g(1, y)[1], name, pos="left")
        c.segment(g(0.4, y), g(1.25, y), color="light", width=0.7)
        dot(c, g(h, y + 0.12), "open", HOT, 0.11)
        dot(c, g(s, y - 0.12), "full", ONE, 0.11)
    dot(c, (4.6, 5.6), "open", HOT, 0.11)
    words(c, 4.8, 5.6, "heat", HOT, "right")
    dot(c, (6.6, 5.6), "full", ONE, 0.11)
    words(c, 6.8, 5.6, "entropy", ONE, "right")
