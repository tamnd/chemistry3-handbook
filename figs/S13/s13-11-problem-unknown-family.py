"""S13, Chapter 11, fig:fam-problem-unknown-family. Four members of one family with no names. They stand in no order."""

from _s13 import page
from _s13_11 import card

from chb.figlib import FULL, figure

HIDDEN = (("A", "Br", "red-brown"), ("B", "F", "pale yellow"), ("C", "I", "dark grey"), ("D", "Cl", "yellow-green"))
HEAD = ("member", "melts at", "boils at", "price of one electron", "colour")
XS = (1.2, 3.6, 6.0, 9.0, 12.0)


@figure("s13-11-problem-unknown-family", size=(FULL, 1.9), kind="drawing",
        alt="A table with four members of a family. A melts at minus 7 and boils at 59 degrees, costs 11.84 electronvolts and is red-brown. B: minus 220, minus 188, 17.42, pale yellow. C: 114, 185, 10.46, dark grey. D: minus 101, minus 34, 13.01, yellow-green.")
def table(c):
    page(c, FULL, 1.9)
    for x, words in zip(XS, HEAD):
        c.text((x, 4.3), words, pos="center", size="footnotesize", color="mutedtext")
    c.segment((0.3, 3.95), (13.3, 3.95), color="ink", width=1.0)
    for j, (name, s, colour) in enumerate(HIDDEN):
        y, k = 3.45 - 0.8 * j, card(s)
        c.text((XS[0], y), name, pos="center")
        for x, v in ((XS[1], rf"{k.melting:.0f}\ \mathrm{{^\circ C}}"), (XS[2], rf"{k.boiling:.0f}\ \mathrm{{^\circ C}}"), (XS[3], rf"{k.price:.2f}\ \mathrm{{eV}}")):
            c.label((x, y), v, pos="center", tick=True)
        c.text((XS[4], y), colour, pos="center")
        c.segment((0.3, y - 0.4), (13.3, y - 0.4), color="muted", width=0.5)
