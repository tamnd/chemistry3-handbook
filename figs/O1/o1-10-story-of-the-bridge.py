"""O1, Chapter 10, fig:alk-story-bridge. Two dates."""

from _o1_10 import GREY, LOW, RIGHT, bones, page, words

from chb.figlib import FULL, figure

H = 2.0


def bridge_ring(c, x, y, cages):
    at = bones(c, x, y, [(-0.5, 0), (0.5, 0), (0, 0.866)], [(0, 1)], unit=0.8)
    top = at[2]
    for k in (0, 1):
        c.segment(at[k], (top[0] + (-0.14 if k == 0 else 0.14), top[1] - 0.22), width=0.9)
    words(c, top[0], top[1], r"$\mathrm{Br}^{+}$")
    if cages:
        for s, p in ((-1, at[0]), (1, at[1])):
            mid = (p[0] + s * 0.435, p[1] - 0.25)
            hexa = [(mid[0] + 0.5 * u, mid[1] + 0.5 * v) for u, v in ((-0.87, 0.5), (0, 1), (0.87, 0.5), (0.87, -0.5), (0, -1), (-0.87, -0.5))]
            c.path(hexa, width=0.9, closed=True)
            c.path([hexa[0], mid, hexa[2]], width=0.7)
            c.path([mid, hexa[4]], width=0.7)


@figure("o1-10-story-of-the-bridge", size=(FULL, H), kind="story",
        alt="A line from 1937 to 1985. At 1937 a ring of two carbon atoms and a bromine atom with a plus sign, and the words: proposed, because the products are "
            "trans. At 1985 the same ring with a cage at each end, and the words: seen in a crystal. Between them: 48 years.")
def story(c):
    page(c, FULL, H)
    assert 1985 - 1937 == 48
    y = 1.75
    c.path([(0.4, y), (13.1, y)], width=0.9, arrow="->")
    for x, year, lines, colour in ((2.7, "1937", ["proposed: the products", "come from two sides"], LOW), (10.6, "1985", ["seen in a crystal,", "with two cages beside it"], RIGHT)):
        c.circle((x, y), 0.1, fill=colour, color=colour, width=0.6)
        words(c, x + 0.6, y + 0.32, year, colour)
        for k, t in enumerate(lines):
            words(c, x, y - 0.5 - 0.42 * k, t)
        bridge_ring(c, x, y + 1.5, year == "1985")
    words(c, 6.65, y + 0.32, "48 years", GREY)
