"""E1, Chapter 13, fig:cla-vote-again. The three packs of the first page, each with the question that is still open, and stars for the second vote."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, PLUM, front, note, star

from chb.figlib import FULL, figure


@figure("e1-13-vote-again", size=(FULL, 3.3), kind="drawing",
        alt="The three packs of the first page: chemical-free, 100 percent natural, clinically tested. Under each stand a short verdict and five empty stars. The "
            "verdicts are: false for every pack; says where from, not how safe; tested how, and what came out?")
def packs(c):
    page(c, FULL, 3.3)
    for x, name, words, colour, kind, says in ((0.9, "face cream", ("chemical-", "free"), FRONT, "tube", ("false for every pack", "with something in it")),
                                               (5.1, "shampoo", (r"100\,\% ", "natural"), BACK_SIDE, "bottle", ("says where from,", "and not how safe")),
                                               (9.3, "toothpaste", ("clinically", "tested"), PLUM, "box", ("how many people, and", "what came out?"))):
        front(c, x, 3.65, 3.2, 3.9, name, words, colour, kind)
        note(c, x + 1.6, 2.75, says, "center", colour)
        for k in range(5):
            star(c, x + 0.5 + 0.55 * k, 1.35)
        note(c, x + 1.6, 0.6, "second vote", "center", "mutedtext")
