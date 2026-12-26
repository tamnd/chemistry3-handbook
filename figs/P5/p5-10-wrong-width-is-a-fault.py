"""P5, Chapter 10, fig:wid-wrong-fault. What a better machine does to a line: the wrong picture and the right one."""

import math

from _p5 import cross, hook
from _p5_10 import FULL, GREY, INK, MEET, RIGHT, TOOL, WRONG, W, Graph, figure, page, say, says

H = 2.85
TRUE = 1.0


@figure("p5-10-wrong-width-is-a-fault", size=(FULL, H), kind="drawing",
        alt="Two rows of three hills, for a blunt, a better and the best machine. In the upper row, with a cross, the hill gets thinner each time until it is a needle. In the lower row, with a hook, it gets thinner from the first to the second machine and then stays as wide as it is.")
def draw(c):
    page(c, FULL, H)
    for x, w in ((4.6, "blunt machine"), (8.0, "better machine"), (11.4, "best machine")):
        say(c, x, 6.95, w, color=GREY)
    for y, widths, colour, words in ((3.75, (2.2, 0.9, 0.06), WRONG, ["each line", "is a needle"]), (0.75, (2.2, 1.12, 1.0), RIGHT, ["the line has", "a width"])):
        (cross if colour == WRONG else hook)(c, 0.55, y + 1.2)
        say(c, 1.0, y + 1.4, words, pos="right", color=colour)
        for x, w in zip((4.6, 8.0, 11.4), widths, strict=True):
            g = Graph(c, (x - 1.5, y, x + 1.5, y + 2.6), (-3, 3), (0, 1.05))
            p = [(k / 50, 2 ** -((2 * k / 50 / w) ** 2)) for k in range(-150, 151)]
            g.area(p, MEET, 0.8)
            g.line(p, MEET, 1.6)
            c.segment((x - 1.5, y), (x + 1.5, y), color=GREY, width=1.0)
    says(c, W - 0.2, 0.25, "drawn")
