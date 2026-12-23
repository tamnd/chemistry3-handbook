"""O1, Chapter 13, fig:oxy-creeps. Ethoxyethane and oxygen give a hydroperoxide beside the oxygen atom of the ether."""

from _o1_13 import OUT, arrow, lines, mark, page, star, words

from chb.figlib import FULL, figure

H = 1.9
RED = "#C8102E"
C3 = (180, "H_3C", 1, "ink", -0.13)


@figure("o1-13-oxygen-creeps-in", size=(FULL, H), aspect="auto", kind="structure",
        alt="On the left ethoxyethane with a marked hydrogen atom on the carbon atom beside the oxygen atom. An arrow with the words oxygen of the air and months. On the "
            "right the same molecule with the group OOH in the place of the marked hydrogen atom. The bond between the two oxygen atoms is marked as weak.")
def creeps(c):
    page(c, FULL, H)
    y = 1.9
    for x, parts in ((2.0, ((90, "H", 1, OUT), (270, "H", 1, "ink"))), (8.75, ((90, "O", 1, RED), (270, "H", 1, "ink")))):
        mark(c, (x, y + 0.95), OUT, 0.3, 0.75)
        star(c, (x, y), (C3, *parts, (0, "O", 1, RED)))
        c.segment((x + 1.16, y), (x + 1.68, y), color="ink", width=0.9)
        words(c, x + 2.35, y, "$\\mathrm{CH_2CH_3}$")
    x = 8.75
    mark(c, (x + 1.0, y + 0.95 + 0.55), OUT, 0.3, 0.75)
    c.segment((x + 0.19, y + 1.06), (x + 0.79, y + 1.38), color=OUT, width=1.6)
    c.text((x + 1.0, y + 1.5), "$\\mathrm{O}$", color=RED)
    c.segment((x + 1.22, y + 1.5), (x + 1.75, y + 1.5), color="ink", width=0.9)
    c.text((x + 1.95, y + 1.5), "$\\mathrm{H}$")
    words(c, x + 0.25, y + 1.85, "a weak bond", OUT, "left")
    arrow(c, (5.35, y), (7.0, y))
    words(c, 6.18, y + 0.35, "$\\mathrm{O_2}$, light")
    words(c, 6.18, y - 0.4, "months", "mutedtext")
    words(c, 2.9, 0.25, "ethoxyethane", "mutedtext")
    words(c, 9.65, 0.25, "a peroxide", "mutedtext")
    assert lines
