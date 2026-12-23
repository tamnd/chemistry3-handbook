"""E1, Chapter 4, fig:sun-two-films. Solution: how much light passes the thin half, the thick half, both together, and an even film."""

from _e1_04 import CREAM, UVB, page, quad, say, tint

from chb.figlib import FULL, figure

THIN, THICK = 100 * 30 ** -0.5, 100 * 30 ** -1.5
MEAN = (THIN + THICK) / 2
assert [round(v, 1) for v in (THIN, THICK, MEAN, 100 / 30)] == [18.3, 0.6, 9.4, 3.3]
assert round(100 / MEAN, 1) == 10.6 and round(THIN / (THIN + THICK), 2) == 0.97


@figure("e1-04-solution-two-films", size=(FULL, 2.2), kind="graph",
        alt="Four lying bars of the light that goes through. Thin half: 18.3 percent. Thick half: 0.6 percent. Both halves together: 9.4 percent, which is a number of 10.6. Even film: 3.3 percent, which is 30.")
def films(c):
    page(c, FULL, 2.2)
    x0, k = 5.0, 0.3
    say(c, 0.2, 5.25, "light that goes through, of 100 parts", "mutedtext", "right")
    for y, name, v, t, colour in ((4.4, "the half with half the cream", THIN, "18.3", CREAM), (3.35, "the half with one and a half", THICK, "0.6", CREAM), (2.1, "both halves together", MEAN, "9.4, so the number is 10.6", UVB), (1.05, "the same cream, spread evenly", 100 / 30, "3.3, so the number is 30", UVB)):
        say(c, 0.2, y, name, pos="right")
        quad(c, x0, y - 0.3, x0 + k * v, y + 0.3, fill=tint(colour, 0.5), colour=colour)
        say(c, x0 + k * v + 0.15, y, t, pos="right")
    c.segment((0.2, 2.75), (13.2, 2.75), color="muted", width=0.6)
