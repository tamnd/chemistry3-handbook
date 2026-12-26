"""F6, Chapter 13, fig:nmt-clump-or-chain. The two pictures of 1920: a crowd of small rings, and one chain."""

from _f6_13 import FULL, GREY, bold, chain, figure, math, page, places, ring, say, smooth, wander

SPOTS = places(5, (1.1, 1.9, 5.5, 5.3), 24, 0.7)


@figure("f6-13-clump-or-chain", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left, about twenty small rings of three beads lie close together, and grey dashed lines join neighbours. Right, about seventy beads hang on one thick line that turns through a space of the same size.")
def two(c):
    page(c, FULL, 2.6)
    for i, a in enumerate(SPOTS):
        for b in SPOTS[:i]:
            d = math.dist(a, b)
            if d < 1.05:
                u = 0.27 / d
                p, q = (tuple(m[i] + (1 - 2 * k) * u * (b[i] - a[i]) for i in (0, 1)) for k, m in enumerate((a, b)))
                c.segment(p, q, color=GREY, width=1.1, dash="dashed")
    for k, (x, y) in enumerate(SPOTS):
        ring(c, x, y, 0.25, turn=0.7 * k)
    chain(c, smooth(wander(33, (7.9, 1.8, 12.4, 5.4), 72, 0.36), 2), bead=0.085, every=2)
    c.segment((6.73, 0.4), (6.73, 6.4), color=GREY, width=0.6, dash="dashed")
    for x, name, words in ((3.3, "the clump", "24 small molecules, held by weak forces"), (10.15, "the chain", "one molecule, held by bonds")):
        say(c, x, 6.15, bold(name), size="small")
        say(c, x, 0.95, words)
    say(c, 3.3, 0.45, "What will separate them?", color=GREY)
    say(c, 10.15, 0.45, "What will cut it?", color=GREY)
