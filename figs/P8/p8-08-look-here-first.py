"""P8, Chapter 8: the signs of the figures: head, tail, small ion, single molecule and ball."""

from _p8_08 import FULL, cut, figure, page, pool, soap, sodium, words


@figure("p8-08-look-here-first", size=(FULL, 2.45), kind="drawing",
        alt="How to read the figures. A large surfactant: a red ball with a minus is the head that water holds, and a yellow zigzag is the "
            "tail that water does not hold. A small white ball with a plus is its sodium ion. In a blue field of water there are a "
            "single molecule on the left and a ball of eighteen on the right, heads outside.")
def look(c):
    page(c, FULL, 2.45)
    soap(c, (1.0, 5.0), 0, -1, 4.3, 0.42, corners=12, swing=0.17, width=2.4)
    sodium(c, (1.0, 4.05), 0.2)
    words(c, 0.3, 5.85, "head: water holds it", pos="right")
    words(c, 3.75, 4.35, "tail: water does not hold it")
    words(c, 1.4, 3.85, "its small ion, here sodium", pos="right")
    words(c, 0.3, 2.9, ["A corner of the zigzag is a carbon", "with its hydrogens."], pos="right", colour="mutedtext")
    words(c, 0.3, 1.5, ["Many figures cut a ball open and", "show only some of its members."], pos="right", colour="mutedtext")
    pool(c, 6.7, 0.9, 13.2, 6.0, skin=False)
    soap(c, (7.4, 3.0), 70, -1, 1.1, 0.16, bend=25)
    sodium(c, (7.75, 2.65), 0.09)
    words(c, 8.0, 1.3, "single")
    cut(c, (11.1, 3.75), 18, length=1.15, r=0.16, core=0.12)
    words(c, 11.1, 1.3, "a ball, cut open")
