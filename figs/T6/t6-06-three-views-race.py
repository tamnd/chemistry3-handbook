"""T6, Chapter 6, fig:rwy-three-views-race. A closed vessel that makes heat, in three views: the vessel, the molecules, the two curves."""

import math

from _t6 import GREY, MADE, REMOVED, mol, page, panel, plot, rect, scatter, tint, words
from _t6_06 import blue, glass, red, wavy

from chb.figlib import FULL, figure


@figure("t6-06-three-views-race", size=(FULL, 2.95), kind="three-views",
        alt="Three views of a vessel that warms itself. What you see: a closed vessel with a thermometer that rises, with blue wavy "
            "arrows of heat that leave through the wall. What the molecules do: a cool box with short arrows and one new B, a warm "
            "box with long arrows and four new B. What the symbols say: a red curve of the heat made that gets steeper, and a "
            "straight blue line of the heat removed that it leaves below.")
def views(c):
    page(c, FULL, 2.95)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    rect(c, 1.2, 2.3, 3.2, 4.9, colour="ink", width=1.8, fill=tint(MADE, 0.8))
    glass(c, 2.2, 3.0, 2.7, 0.75, MADE, r=0.11)
    for y in (2.8, 3.6, 4.4):
        wavy(c, (1.15, y), (0.45, y), width=1.4)
        wavy(c, (3.25, y), (3.95, y), width=1.4)
    words(c, 2.25, 6.2, "heat leaves by the wall", colour=REMOVED)
    words(c, 2.25, 0.95, ["Warmer, and then", "warmer still."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    for x0, few, ink in ((4.8, 1, REMOVED), (6.85, 4, MADE)):
        rect(c, x0, 1.9, x0 + 1.85, 5.6, colour=ink, width=1.4)
        for k, (x, y) in enumerate(scatter(8, x0 + 0.2, 2.2, x0 + 1.65, 5.3, r=0.17, seed=5)):
            mol(c, x, y, "B" if k < few else "A", r=0.14)
            a = 0.9 + 1.9 * k
            r = 0.3 if few == 1 else 0.46
            c.arrow((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), color=GREY, width=0.8)
    words(c, 5.72, 6.05, "at first", colour=REMOVED)
    words(c, 7.78, 6.05, "warmer", colour=MADE)
    words(c, 6.75, 0.95, ["They hit harder, so more", "react and make heat."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    at = plot(c, (9.6, 2.5, 12.8, 5.6), (300, 330), (0, 12), (), ())
    red(c, at, 300, 330, top=12, width=2.2)
    blue(c, at, 0.2, top=5.6, width=1.6)
    words(c, 11.2, 2.15, "temperature", colour="mutedtext")
    words(c, 9.6, 6.25, "heat", pos="right", colour="mutedtext")
    words(c, 11.2, 1.55, r"$\psi > 1/e$")
    words(c, 11.2, 0.95, ["The two never meet."])
