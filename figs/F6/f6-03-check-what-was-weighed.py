"""F6, Chapter 3, fig:scp-what-weighed. Seven quantities of the tree in the pot, for chk:scp-what-weighed."""

from _f6_03 import FULL, W, canvas, card, figure, leaf, pot, say, tree

ITEMS = ("the tree at the start", "the tree at the end", "the dry earth at the start", "the dry earth at the end", "the leaves of four autumns", "the water that he poured in", "the gas that the leaves took from the air")


@figure("f6-03-check-what-was-weighed", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left a willow in a pot with some fallen leaves. Right a list with seven empty boxes: the tree at the start, the tree at the end, the dry earth at the start, the dry earth at the end, "
            "the leaves of four autumns, the water that he poured in, the gas that the leaves took from the air.")
def seven(c):
    canvas(c, FULL, 2.4)
    top = pot(c, 2.4, 0.5, 1.7, 1.25)
    tree(c, 2.4, top, 1.5)
    c.segment((0.3, 0.44), (4.6, 0.44), width=1.0)
    for x, y, a in ((0.6, 0.55, 0.2), (1.1, 0.62, -0.1), (3.5, 0.55, 0.3), (3.9, 0.66, -0.2)):
        leaf(c, x, y, a, 0.45, colour="#A16207")
    for k, words in enumerate(ITEMS):
        y = 5.6 - 0.83 * k
        card(c, 5.4, y - 0.37, W - 0.1, y + 0.37)
        c.rounded_rect(5.6, y - 0.19, 5.98, y + 0.19, 0.03, width=0.9, fill="white")
        say(c, 6.3, y, words, pos="right")
