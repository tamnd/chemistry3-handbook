"""E1, Chapter 4, fig:sun-uva. The rule of one third: two bottles with the same SPF, one with the sign and one without it."""

from _e1_04 import UVA, UVB, cross, page, quad, say, tint

from chb.figlib import FULL, figure


@figure("e1-04-uva-circle", size=(FULL, 2.1), kind="drawing",
        alt="Two pairs of bars. Lotion A has SPF 30 and a UVA factor of 12, more than the third, which is 10. It may have the letters UVA in a circle. Lotion B has SPF 30 and a UVA factor of 5, and it may not.")
def third(c):
    page(c, FULL, 2.1)
    k = 0.23
    for y, name, u, good in ((3.55, "A", 12, True), (1.3, "B", 5, False)):
        say(c, 0.2, y, f"lotion {name}", pos="right")
        quad(c, 3.3, y + 0.08, 3.3 + 30 * k, y + 0.55, fill=tint(UVB, 0.5), colour=UVB)
        quad(c, 3.3, y - 0.55, 3.3 + u * k, y - 0.08, fill=tint(UVA, 0.5), colour=UVA)
        say(c, 3.15, y + 0.32, "SPF", UVB, "left")
        say(c, 3.15, y - 0.32, "UVA", UVA, "left")
        say(c, 3.3 + 30 * k + 0.15, y + 0.32, "30", pos="right")
        say(c, 3.3 + max(u, 10) * k + 0.2, y - 0.32, str(u), pos="right")
        c.circle((12.0, y), 0.55, color="ink", width=1.3, fill="white")
        say(c, 12.0, y, "UVA")
        if not good:
            cross(c, 12.0, y, 0.5, UVB, 2.0)
    x = 3.3 + 10 * k
    c.segment((x, 0.45), (x, 4.4), color="ink", width=1.1, dash="dashed")
    say(c, x, 4.75, "one third of 30")
