"""P4, Chapter 10, fig:whl-turns. Three chains with one start each: 3 turns, 12 turns, and the two hundred of 1907."""

from _p4_10 import FORWARD, FULL, GREY, HIDDEN, math, np, page, tint

from chb.figlib import figure

STEP, R = 0.62, 0.24


def loops(c, x, y, n, colour=FORWARD):
    """n turns in a row from x on, each a small ring with an arrow."""
    for i in range(n):
        m = (x + STEP * i, y)
        c.path([(m[0] + R * math.cos(a), m[1] + R * math.sin(a)) for a in np.linspace(math.radians(120), math.radians(-215), 40)],
               color=colour, width=1.2, arrow="->")
    return x + STEP * n


@figure("p4-10-turns-for-each-start", size=(FULL, 2.3), kind="drawing",
        alt="Three rows. Each row begins with one start. The first has 3 rings and an end, the second has 12 rings and an end, and the third has "
            "rings up to the edge of the page, with the words: about 200, the other 185 do not fit here.")
def turns(c):
    page(c, FULL, 2.3)
    for y, n, words in ((4.95, 3, "3 turns"), (3.1, 12, "12 turns"), (1.25, 15, "about 200 turns: the other 185 do not fit here")):
        c.rounded_rect(0.05, y - 0.33, 1.65, y + 0.33, 0.1, color=HIDDEN, fill=tint(HIDDEN, 0.88), width=0.9)
        c.text((0.85, y), "start", pos="center", color=HIDDEN)
        x = loops(c, 2.15, y, n)
        c.text((1.9, y + 0.62), words, pos="right", gap=0)
        if n < 15:
            c.rounded_rect(x - 0.1, y - 0.33, x + 1.45, y + 0.33, 0.1, color=GREY, fill=tint(GREY, 0.88), width=0.9)
            c.text((x + 0.67, y), "end", pos="center", color=GREY)
        else:
            c.arrow((x - 0.15, y), (13.3, y), color=FORWARD, width=1.4)
