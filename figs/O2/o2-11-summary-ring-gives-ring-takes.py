"""O2, Chapter 11, fig:dzn-summary. The ring that gives and the ring that takes, line by line."""

from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, Ring, group, heading, ion, minus, nitro, panel, plus, say, tint

from chb.figlib import FULL, figure

H = 3.6


@figure("o2-11-summary-ring-gives-ring-takes", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two columns. Left, the ring gives, Chapter 10: an electrophile comes, a plus is between, it stands beside and opposite, a giver there helps, H leaves without its pair. Right, the ring takes, Chapter 11: a nucleophile comes, a minus is between, it stands beside and opposite, a taker there helps, and a leaving group goes with its pair. Each column has a drawing of the ion between.")
def two(c):
    page(c, FULL, H)
    for x, name, chapter, colour in ((4.95, "the ring gives", "Chapter 10", OUT), (10.65, "the ring takes", "Chapter 11", IN)):
        panel(c, x - 2.7, 0.1, x + 2.7, 9.0, colour, tint(colour, 0.95), 1.0)
        heading(c, x, 8.6, name, colour)
        say(c, x, 8.15, chapter, GREY)
    r = Ring(c, 4.95, 6.35, 0.52, ion(1)[1][1])
    r.two(1, "E", "H", (IN, None))
    r.guest(4, "OCH3", CENTRE)
    r.plus_in(4)
    r = Ring(c, 10.65, 6.35, 0.52, ion(1)[1][1])
    r.two(1, "Nu", "X", (IN, OUT))
    nitro(c, r, 4, colour=CENTRE)
    r.minus_in(4)
    rows = (("who comes?", "an electrophile, E", "a nucleophile, Nu"), ("between:", "a plus", "a minus"), ("where?", "beside and opposite", "beside and opposite"), ("who helps?", "a giver at this place", "a taker at this place"), ("who leaves?", "H, without its pair", "X, with its pair"))
    for n, (ask, left, right) in enumerate(rows):
        y = 3.75 - 0.78 * n
        if n:
            c.segment((0.1, y + 0.39), (13.3, y + 0.39), color="light", width=0.7)
        heading(c, 0.1, y, ask, pos="right")
        say(c, 4.95, y, left)
        say(c, 10.65, y, right)
        if n == 1:
            plus(c, (5.65, y))
            minus(c, (11.5, y))
