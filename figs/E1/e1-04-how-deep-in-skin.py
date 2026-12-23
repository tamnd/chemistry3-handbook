"""E1, Chapter 4, fig:sun-deep. How far three kinds of ultraviolet light come: UVC to the ozone, UVB to the outer layer, UVA to the middle one."""

from _e1_04 import BACK, SKINLINE, UVA, UVB, UVC, lines, page, photon, quad, say

from chb.figlib import FULL, figure


@figure("e1-04-how-deep-in-skin", size=(FULL, 2.9), kind="drawing",
        alt="Three arrows from above. UVC stops high in the air, in the ozone. UVB ends in the outer layer of the skin. UVA ends in the middle layer, below it.")
def deep(c):
    page(c, FULL, 2.9)
    quad(c, 0.2, 5.55, 9.4, 6.35, fill="#DCEAF5", layer=BACK)
    say(c, 9.65, 5.95, "ozone, high in the air", pos="right")
    quad(c, 0.2, 2.35, 9.4, 3.35, fill="#EBC09C", layer=BACK)
    quad(c, 0.2, 0.75, 9.4, 2.35, fill="#F3D9C6", layer=BACK)
    quad(c, 0.2, 0.2, 9.4, 0.75, fill="#FBEFD0", layer=BACK)
    for y in (3.35, 2.35, 0.75):
        c.segment((0.2, y), (9.4, y), color=SKINLINE, width=1.4 if y == 3.35 else 0.7)
    lines(c, 9.65, 3.1, ("the outer layer", "(epidermis)"), pos="right")
    lines(c, 9.65, 1.75, ("the middle layer", "(dermis)"), pos="right")
    say(c, 9.65, 0.45, "fat below", pos="right")
    for x, end, colour, name, n in ((1.8, 5.75, UVC, "UVC", 3), (4.6, 2.65, UVB, "UVB", 11), (7.4, 1.35, UVA, "UVA", 11)):
        photon(c, (x, 7.0), (x, end), colour, 0.14, n, 1.6)
        say(c, x + 0.35, 6.75, name, colour, "right")
    say(c, 9.65, 4.45, "not to scale", "mutedtext", "right")
