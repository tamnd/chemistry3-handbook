"""F6, Chapter 8, fig:smo-light. The angle of a mixture of a right and a left form against the share of the right form."""

from _f6_08 import GREY, INK, SOURCE, WIDE, canvas, figure, plane, say

PURE = 12.0                                          # an invented angle for the pure right form
angle = lambda right: PURE * (right - (100 - right)) / 100
assert angle(75) == 6.0
assert angle(50) == 0
assert angle(0) == -PURE


@figure("f6-08-light-turned-both-ways", size=(WIDE, 2.75), aspect="auto", kind="graph",
        alt="A straight line from minus 12 degrees at 0 percent of the right form to plus 12 degrees at 100 percent. At 50 percent it goes through zero, and there stands: racemic acid. At 75 percent it is at plus 6 degrees.")
def line(c):
    canvas(c, WIDE, 2.75)
    at = plane(c, (1.1, 1.25, 10.2, 6.2), (0, 100), (-12, 12), (0, 25, 50, 75, 100), (-12, -6, 0, 6, 12), r"share of the right form, in \%", "angle, in degrees")
    c.segment(at(0, 0), at(100, 0), color=GREY, width=1.0)
    c.segment(at(0, angle(0)), at(100, angle(100)), color=INK, width=1.9)
    for right, words, pos, dx, dy in ((0, "only the left form", "right", 1.05, 0.3), (100, "only the right form", "left", -0.35, 0.32), (75, r"75 and 25: $+6.0$", "left", -0.2, 0.28), (50, "50 and 50: racemic acid", "right", 0.2, -0.32)):
        x, y = at(right, angle(right))
        c.circle((x, y), 0.1, color=SOURCE if right == 50 else INK, fill=SOURCE if right == 50 else INK)
        say(c, x + dx, y + dy, words, pos=pos, color=SOURCE if right == 50 else INK)
