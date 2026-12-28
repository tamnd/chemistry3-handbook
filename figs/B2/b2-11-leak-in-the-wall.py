"""B2, Chapter 11, fig:mtc-leak. A closed wall and a wall with a leak."""

from _b2_11 import LABEL, PROTON, atp, heat, machine, page, proton, say, wall, wheel
from chb.figlib import FULL, figure

H = 3.1


@figure("b2-11-leak-in-the-wall", size=(FULL, H), kind="drawing",
        alt="Two pieces of a wall, outside above and inside below, each with a pump and a wheel. Left, five hydrogen ions go out through the pump "
            "and all come back through the wheel, and ATP is made. Right, the wall has a gap beside the wheel; most of the ions come back there, "
            "wavy lines of heat rise beside it, and less ATP is made.")
def draw(c):
    page(c, FULL, H)
    for x, t in ((0.2, "a closed wall"), (6.95, "a wall with a leak")):
        leak = x > 1
        say(c, x + 3.2, 7.5, r"\textbf{" + t + "}")
        if leak:
            wall(c, x, x + 4.72, 4.2, 5.3)
            wall(c, x + 5.2, x + 6.4, 4.2, 5.3)
        else:
            wall(c, x, x + 6.4, 4.2, 5.3)
        machine(c, x + 0.5, 3.9, x + 1.4, 5.6)
        c.arrow((x + 0.95, 3.4), (x + 0.95, 6.15), color=PROTON, width=3.4 if leak else 2.2)
        say(c, x + 0.95, 2.95, "pump")
        wheel(c, x + 3.0, 4.75, 0.72)
        c.arrow((x + 3.72, 6.2), (x + 3.72, 5.3), color=PROTON, width=1.2 if leak else 2.2)
        c.arrow((x + 3.52, 4.1), (x + 3.52, 3.4), color=PROTON, width=1.2 if leak else 2.2)
        for u, v in ((0.4, 6.5), (1.5, 6.65), (2.3, 6.3), (3.1, 6.7), (4.3, 6.45), (5.2, 6.75), (5.9, 6.3)) if not leak else (
                (0.4, 6.5), (1.7, 6.6), (3.1, 6.6), (4.96, 6.75)):
            proton(c, x + u, v)
        if leak:
            c.arrow((x + 4.96, 6.5), (x + 4.96, 3.4), color=PROTON, width=3.0)
            heat(c, x + 5.75, 2.7, 3, 0.9)
            say(c, x + 5.5, 2.2, "heat", color=LABEL)
        n = 1 if leak else 3
        for k in range(n):
            atp(c, x + 0.6 + 0.62 * k, 1.55, 0.25, "")
        say(c, x + 0.35, 0.95, "little ATP" if leak else "much ATP", "right")
        say(c, x + 0.35, 0.45, "the chain runs fast" if leak else "the chain runs as fast as the wheel", "right", "mutedtext")
