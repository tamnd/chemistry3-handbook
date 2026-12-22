"""F2, Chapter 12, fig:nbk-digits. What 5.0 g and 5.00 g say about the mass."""

from _f2_12 import ASK, OK, hand, said

from chb.figlib import WIDE, figure, tint

HIGH = 3.5


def at(m):
    return 5.4 + (m - 5) * 70


@figure("f2-12-digits-that-count", size=(WIDE, HIGH / 2.54), kind="graph",
        alt="A line for the mass from 4.94 to 5.06 g. The entry 5.0 g covers a wide band from 4.95 to 5.05 g. The entry 5.00 g covers a band from 4.995 to 5.005 g, which is ten times narrower.")
def digits(c):
    c.view(0, 10.8, 0, HIGH)
    y = 0.75
    for v, s, half, colour, top in (("5.0 g", "the scale shows tenths", 0.05, ASK, 3.1), ("5.00 g", "the scale shows hundredths", 0.005, OK, 1.95)):
        c.polygon([(at(5 - half), top - 0.62), (at(5 + half), top - 0.62), (at(5 + half), top - 0.32), (at(5 - half), top - 0.32)], fill=tint(colour, 0.45), color=colour, width=0.8)
        hand(c, 1.5, top, v, size="small")
        said(c, 3.0, top, s, color=colour)
    c.path([(at(4.94), y), (at(5.06), y)], width=1.1)
    for i in range(-5, 6):
        big = i in (-5, 0, 5)
        c.segment((at(5 + i / 100), y), (at(5 + i / 100), y + (0.2 if big else 0.12)), width=0.9 if big else 0.6)
        if big:
            said(c, at(5 + i / 100), y - 0.32, f"{5 + i / 100:.2f}", pos="center")
    said(c, 10.0, y - 0.32, "mass, g", pos="center")
