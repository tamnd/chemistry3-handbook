"""M3, Chapter 6, fig:jnc-levels. The bands of an n-type and a p-type crystal at room temperature: the donors have given, the acceptors have taken."""

from _m3_06 import ELECTRON, FULL, HOLE, axis, dot, figure, ion, page, rungs, say


@figure("m3-06-levels-of-a-foreign-atom", size=(FULL, 3.0), kind="graph",
        alt="Two pairs of bands. In the n-type crystal four levels with a plus in a square lie just below the upper band, and four blue electrons are in the upper band. In the p-type crystal "
            "four levels with a minus in a square lie just above the lower band, and four empty rings are in the lower band.")
def two(c):
    page(c, FULL, 3.0)
    axis(c, 0.6, 1.3, 6.6)
    for x, words in ((3.4, "n-type"), (9.3, "p-type")):
        rungs(c, x, 3.4, 1.3, 2.8, 1, n=8)
        rungs(c, x, 3.4, 5.0, 6.5, 0, n=8)
        say(c, x, 0.65, words)
    for d in (-1.2, -0.4, 0.4, 1.2):
        ion(c, 3.4 + d, 4.55, 1)
        dot(c, 3.4 + d, 5.1, ELECTRON)
        ion(c, 9.3 + d, 3.25, -1)
        dot(c, 9.3 + d, 2.7, HOLE)
    say(c, 5.35, 4.55, "donors have", "given", pos="right")
    say(c, 11.2, 3.25, "acceptors", "have taken", pos="right")
    say(c, 5.35, 5.6, "carriers:", "electrons", pos="right")
    say(c, 11.2, 2.2, "carriers:", "electron holes", pos="right")
