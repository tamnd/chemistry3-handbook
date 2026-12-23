"""E1, Chapter 4, fig:sun-baby. A pram in the shade, and what two authorities say about babies, each with its date."""

from _e1_04 import BLUE, TEAL, lines, page, quad, say, sun, tint

from chb.figlib import FILL, FULL, MAIN, figure


@figure("e1-04-baby-in-the-shade", size=(FULL, 2.7), kind="drawing",
        alt="Left: a pram under a wide parasol, with the sun above. Right: two boxes. The NHS, reviewed on 24 March 2026, keeps babies under 6 months out of direct strong sunlight. The FDA, page of 16 October "
            "2026, keeps infants under 6 months out of the sun or in protective clothing, does not recommend sunscreen for them, and sends parents to a doctor.")
def baby(c):
    page(c, FULL, 2.7)
    sun(c, (0.9, 6.0), 0.35)
    c.path([(1.0, 4.2), (1.6, 5.0), (2.7, 5.35), (3.8, 5.0), (4.4, 4.2)], closed=True, color=TEAL, width=1.2, fill=tint(TEAL, 0.6), layer=FILL)
    c.path([(2.7, 5.35), (2.7, 0.75)], color="ink", width=1.4)
    c.path([(1.4, 0.75), (4.9, 0.75)], color="ink", width=1.0)
    c.path([(3.0, 2.5), (4.5, 2.5), (4.35, 1.75), (3.95, 1.45), (3.4, 1.45), (3.1, 1.75)], closed=True, color="ink", width=1.1, fill=tint(BLUE, 0.7), layer=FILL)
    c.path([(3.0, 2.5), (3.05, 3.0), (3.35, 3.3), (3.75, 3.35), (3.75, 2.5)], closed=True, color="ink", width=1.1, fill=tint(BLUE, 0.45), layer=FILL)
    c.path([(4.5, 2.5), (4.85, 3.0)], color="ink", width=1.4)
    for x in (3.35, 4.1):
        c.circle((x, 1.0), 0.25, color="ink", width=1.3, fill="white", layer=MAIN)
    for y0, y1, head, words in ((4.3, 6.6, "NHS, reviewed on 24 March 2026", ("A baby under 6 months stays out of", "direct strong sunlight.")),
                                (0.35, 4.0, "FDA, page of 16 October 2026", ("An infant under 6 months stays out of", "the sun, or wears protective clothing.", "Sunscreen is not recommended.", "A doctor is asked first."))):
        quad(c, 5.5, y0, 13.3, y1, fill=tint(TEAL, 0.94), colour=TEAL, width=0.9)
        say(c, 5.8, y1 - 0.5, rf"\textbf{{{head}}}", pos="right")
        lines(c, 5.8, y1 - 1.18, words, pos="right", step=0.55)
