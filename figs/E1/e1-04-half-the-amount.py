"""E1, Chapter 4, fig:sun-answers. Two rules and one text for the number that is left when a cream for 30 is used thinner."""

from _e1_04 import AMBER, TEAL, UVB, lines, page, say

from chb.figlib import FULL, MAIN, figure
from chb.figlib import physics as ph

assert round(30 ** 0.5, 1) == 5.5 and round(30 ** 0.25, 1) == 2.3


@figure("e1-04-half-the-amount", size=(FULL, 2.7), kind="graph",
        alt="The number of a cream for 30 against the amount, from 0 to 2 milligrams on a square centimetre. A straight line gives 15 at 1 milligram. A curve that multiplies gives 5.5 there. A mark at 10 "
            "is the warning of the European text. At 2 milligrams all of them give 30.")
def answers(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 2.1), (0, 32), box=(1.1, 1.0, 8.2, 5.95))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 5, 10, 15, 20, 25, 30))
    say(c, 4.6, 0.25, "cream in mg on each square centimetre")
    say(c, 0.4, 6.5, "number of the film", pos="right")
    c.segment(f(1, 0), f(1, 32), color="muted", width=0.8, dash="dashed")
    c.path([f(1 / 15, 1), f(2, 30)], color=TEAL, width=2.0)
    c.path([f(k / 50, 30 ** (k / 100)) for k in range(101)], color=UVB, width=2.0, dash="dashed")
    c.segment(f(1, 10), f(1, 15), color=AMBER, width=3.0)
    for x, y, colour in ((1, 15, TEAL), (1, 30 ** 0.5, UVB), (1, 10, AMBER), (2, 30, "ink")):
        c.circle(f(x, y), 0.11, color=colour, width=1.0, fill=colour, layer=MAIN)
    for y, colour, words in ((5.3, TEAL, ("half the cream,", "half the number: 15")), (3.75, AMBER, ("warning of the EU text:", "down to a third: 10")), (2.2, UVB, ("half the cream,", "the square root: 5.5"))):
        lines(c, 9.2, y, words, pos="right", colour=colour)
    say(c, f(1, 15)[0] - 0.15, f(1, 15)[1] + 0.25, "15", TEAL, "left")
    say(c, f(1, 10)[0] + 0.15, f(1, 10)[1], "10", AMBER, "right")
    say(c, f(1, 5.5)[0] + 0.15, f(1, 4.6)[1], "5.5", UVB, "right")
