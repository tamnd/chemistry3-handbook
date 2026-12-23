"""E1, Chapter 4, fig:sun-mirror. What films of zinc oxide and titanium dioxide throw back: little in the ultraviolet, much in visible light (Cole 2016)."""

from _e1_04 import UVB, VIS, lines, page, quad, say, tint

from chb.figlib import FULL, figure


@figure("e1-04-absorb-or-scatter", size=(FULL, 2.0), kind="graph",
        alt="Two lying bars. In the ultraviolet a film of mineral filter throws back 4 to 5 percent and takes nearly all of the rest. In visible light it throws back up to 60 percent and lets the rest pass.")
def shares(c):
    page(c, FULL, 2.0)
    x0, k = 3.1, 0.1
    for y, name, colour, back, a, b in ((3.7, "ultraviolet light", UVB, 5, "thrown back: 4 to 5 percent", "the grains take nearly all of the rest"), (1.55, "visible light", VIS, 60, "thrown back: up to 60 percent", "the rest goes on into the skin")):
        say(c, x0 - 0.2, y, name, colour, "left")
        quad(c, x0, y - 0.35, x0 + 100 * k, y + 0.35, fill=tint(colour, 0.35) if back == 5 else "#F4F4F5", colour="muted")
        quad(c, x0, y - 0.35, x0 + back * k, y + 0.35, fill="white", colour="ink", width=1.2)
        say(c, x0, y + 0.68, a, pos="right")
        say(c, x0 + 100 * k, y - 0.72, b, "mutedtext", "left")
