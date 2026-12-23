"""E1, Chapter 4, fig:sun-uneven. The number of a film for 30 when cream moves from one half of the skin to the other half."""

from _e1_04 import CREAM, SKIN, UVB, lines, number, page, quad, say, film

from chb.figlib import FULL, MAIN, figure
from chb.figlib import physics as ph


def left(s):
    """The number that is left when one half has the share 1 - s of the right thickness and the other half has 1 + s."""
    return number(30, ((0.5, 1 - s), (0.5, 1 + s)))


assert [round(left(s), 1) for s in (0, 0.5, 1)] == [30.0, 10.6, 2.0]


@figure("e1-04-uneven-film", size=(FULL, 2.8), kind="graph",
        alt="The number of a film against the part of the cream that has moved from one half to the other. It falls from 30 for the even film to 10.6 when half of it has moved, and to 2.0 when all of it "
            "has moved. Beside the curve stand the three films: even, thin and thick, bare and double.")
def uneven(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 1), (0, 32), box=(1.1, 1.0, 7.3, 6.2))
    f.axes("", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 10, 20, 30), xticklabels=("0", "1/4", "1/2", "3/4", "all"))
    c.path([f(k / 100, left(k / 100)) for k in range(101)], color=UVB, width=2.0)
    say(c, 4.2, 0.25, "part of the cream that moves to the other half")
    say(c, 0.4, 6.75, "number of the film", pos="right")
    for s, t, pos, dy in ((0, "30", "right", 0.25), (0.5, "10.6", "right", 0.3), (1, "2.0", "left", 0.35)):
        c.circle(f(s, left(s)), 0.1, color=UVB, width=1.0, fill=UVB, layer=MAIN)
        q = f(s, left(s))
        say(c, q[0] + (0.15 if pos == "right" else 0), q[1] + dy, t, pos=pos)
    for y, s, words in ((5.2, 0.0, "even: 30"), (3.2, 0.5, "half as thick, and half more: 10.6"), (1.2, 1.0, "bare, and double: 2.0")):
        quad(c, 8.3, y - 0.45, 12.7, y, fill=SKIN)
        for x0, t in ((8.3, 1 - s), (10.5, 1 + s)):
            if t:
                film(c, x0, x0 + 2.2, y, y + 0.36 * t)
        lines(c, 10.5, y - 0.8, (words,))
    say(c, 10.5, 6.45, "the same cream, three ways", CREAM)
