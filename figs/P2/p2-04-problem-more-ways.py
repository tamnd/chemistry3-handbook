"""P2, Chapter 4, fig:why-problem-more-ways. Three small solids with their packets of energy; the reader counts the ways."""

from _p2_04 import SURR, blocks, ways

from chb.figlib import FULL, figure

SOLIDS = (("A", (1, 0, 2, 1), 2), ("B", (0, 1, 0, 1, 1, 0), 3), ("C", (2, 0, 3), 3))
assert [ways(len(p), sum(p)) for _, p, _ in SOLIDS] == [35, 56, 21]


@figure("p2-04-problem-more-ways", size=(FULL, 1.5), kind="drawing",
        alt="Three solids as squares with dots. A has four squares with 1, 0, 2 and 1 dots. B has six squares with 0, 1, 0, 1, 1 "
            "and 0 dots. C has three squares with 2, 0 and 3 dots.")
def problem_more_ways(c):
    c.view(-1.0, 13.0, -0.4, 3.4)
    for (word, places, cols), x in zip(SOLIDS, (0, 4.4, 9.8), strict=True):
        high = -(-len(places) // cols)
        blocks(c, x, 1.0 + high / 2, places, SURR, cols=cols)
        c.text((x + cols / 2, 2.7), word, pos="center")
