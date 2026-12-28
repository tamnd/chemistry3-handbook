"""T3, Chapter 5, fig:cbr-cycle. Four steps of a turn, and a side door through which the metal leaves."""

from _t3 import GONE, ROUND, arrow, box, link, page, says, words

from chb.figlib import figure


@figure("t3-05-cycle-with-a-hole", size=(5.3, 3.5), kind="story",
     alt="A round of four boxes joined by violet arrows: empty place, molecule on the metal, hydrogen on the metal, oxygen fetches the hydrogen. From the third box an ochre arrow leads out through a side door to a box: grains grow together, a foreign atom sits on it, washed out.")
def cycle(c):
    page(c, 5.3, 3.5)
    x, y = 4.6, 4.45
    b = [box(c, x, y + 2.9, 3.3, 0.95, "an empty place", ROUND), box(c, x + 2.7, y, 3.0, 1.35, ["the molecule", "sits on the metal"], ROUND),
         box(c, x, y - 2.9, 3.3, 1.35, ["the metal holds", "two atoms of H"], ROUND), box(c, x - 2.7, y, 3.0, 1.35, ["oxygen comes,", "water leaves"], ROUND)]
    for i in range(4):
        link(c, b[i], b[(i + 1) % 4], colour=ROUND, width=1.6)
    words(c, x, y, "one turn", colour=ROUND)
    d = box(c, 11.35, y - 2.05, 3.5, 2.3, ["grown together,", "a foreign atom on it,", "or washed out"], GONE)
    arrow(c, [(x + 1.75, y - 2.9), (9.5, y - 2.9)], "gone")
    words(c, 11.35, y - 0.55, "the side door", colour=GONE)
    words(c, 8.0, y - 2.5, "1 in 1000", colour=GONE)
    says(c, 13.2, 8.3, "our number for the door")
