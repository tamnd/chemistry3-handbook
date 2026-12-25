"""P5, Chapter 2, fig:jmp-rules. The rules of the chapter, the zero behind each one, and the chapters where they work."""

from _p5_02 import FULL, GREY, JUMP, SHAKE, TURN, figure, page, say

H = 2.75
ROWS = (("an electron in a box", "$n$ even to odd, or odd to even", "left and right halves cancel", "2, 12", JUMP, "dotted"),
        ("anything with a middle", "even to odd, or odd to even", "left and right halves cancel", "7, 9, 12", JUMP, "dotted"),
        ("a perfect spring", r"$\Delta v = \pm1$", "states at right angles", "4, 5, 6", SHAKE, "dashed"),
        ("a turning stick", r"$\Delta J = \pm1$", "states at right angles", "3, 5", TURN, "solid"),
        ("two electrons", "the spin stays", "spins at right angles", "12", GREY, "dash dot"))


@figure("p5-02-table-of-rules", size=(FULL, H), kind="drawing",
        alt="A table with five rows. A box and anything with a middle: even goes to odd, because the left and the right half cancel. A perfect spring: v changes by one. A turning stick: J changes by one. Two electrons: the spin stays. In these three the states are at right angles.")
def draw(c):
    page(c, FULL, H)
    cols = (0.45, 4.35, 8.05, 12.1)
    for x, t in zip(cols, ("what jumps", "the rule", "the zero", "Chapters"), strict=True):
        say(c, x, 6.5, t, color="mutedtext")
    c.segment((0.1, 6.1), (13.36, 6.1), width=0.9)
    for k, (what, rule, zero, chapters, colour, dash) in enumerate(ROWS):
        y = 5.5 - 1.08 * k
        c.segment((0.22, y - 0.36), (0.22, y + 0.36), color=colour, width=3, dash=dash)
        say(c, cols[0], y, what, color=colour if colour != GREY else "ink")
        if k == 0 or k == 1:
            say(c, cols[1], y + 0.22, "even to odd,")
            say(c, cols[1], y - 0.22, "odd to even")
        else:
            say(c, cols[1], y, rule)
        if "halves" in zero:
            say(c, cols[2], y + 0.22, "the left and the right")
            say(c, cols[2], y - 0.22, "half cancel")
        else:
            say(c, cols[2], y, zero)
        say(c, cols[3], y, chapters)
        c.segment((0.1, y - 0.54), (13.36, y - 0.54), color="light", width=0.7)
