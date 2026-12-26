"""M1, Chapter 11, fig:tac-coin-or-pattern. Three chains of 21 units drawn from the same twenty lots: by a coin, by a site that errs once in ten, and by the end of the chain that changes once in ten."""

from _m1_11 import GREY, WRONG, comb, dyads, hands, page, words
from chb.figlib import FULL, figure


@figure("m1-11-coin-or-pattern", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three chains seen from the edge. The first has groups on both sides without order. The second has two single groups on the wrong side. The third changes its side twice and stays there.")
def coin_or_pattern(c):
    page(c, FULL, 2.6)
    for y, rule, title in ((5.45, "coin", "a coin"), (3.4, "site", "the site"), (1.35, "end", "the end")):
        word = hands(rule, 21)
        words(c, 0.2, y, title, pos="right")
        xs = comb(c, 2.45, y, word, step=0.51, high=0.42, r=0.12)
        for a, b, d in zip(xs, xs[1:], dyads(word), strict=False):
            if d == "r":
                words(c, (a + b) / 2, y - 0.85, "$r$", colour=WRONG)
    words(c, 0.2, 0.05, "not marked: $m$", pos="right", colour=GREY)
