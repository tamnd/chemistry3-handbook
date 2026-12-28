"""T4, Chapter 10, fig:ole-check-bag-or-pipe. Three chains P, Q and R without their names."""

from _t4_10 import METAL, W92, chain, figure, says, words

H = 2.7


@figure("t4-10-check-bag-or-pipe", size=(W92, H), kind="drawing",
        alt="Three long lines. P is straight with many short branches. Q has no branches. R has long and short branches at irregular places.")
def views(c):
    c.view(0, 2.54 * W92, 0, 2.54 * H)
    chain(c, 1.2, 6.0, 10.4, METAL, [(0.04 + 0.07 * k, 0.3 * (-1) ** (k + 1), -0.1) for k in range(14)], wave=0.07, seed=1.0)
    chain(c, 1.2, 4.5, 10.4, METAL, wave=0.07, seed=2.0)
    chain(c, 1.2, 2.3, 10.4, METAL, [(0.08, 0.3, 0.1), (0.2, 1.1, 1.1), (0.33, -0.3, 0.12), (0.42, -1.1, -0.9), (0.6, 0.32, -0.1), (0.72, 1.15, 0.9), (0.85, -0.3, 0.1)], wave=0.13, seed=1.5)
    for y, name in ((6.0, "P"), (4.5, "Q"), (2.3, "R")):
        words(c, 0.6, y, name)
    says(c, 11.9, 0.4, "drawn, not to scale")
