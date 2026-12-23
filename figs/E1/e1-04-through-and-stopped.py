"""E1, Chapter 4, fig:sun-through. How much of the reddening light passes a film for 6, 15, 30, 50 and 100, and how much is stopped."""

from _e1_04 import CREAM, UVB, page, quad, say, tint

from chb.figlib import FULL, figure

LABELS = (6, 15, 30, 50, 100)
assert [round(100 / n, 1) for n in LABELS] == [16.7, 6.7, 3.3, 2.0, 1.0]


@figure("e1-04-through-and-stopped", size=(FULL, 2.4), kind="graph",
        alt="Five lying bars of 100 percent. Through a film for 6 pass 16.7 percent of the reddening light, for 15 pass 6.7, for 30 pass 3.3, for 50 pass 2.0, for 100 passes 1.0 percent. The rest is stopped.")
def through(c):
    page(c, FULL, 2.4)
    x0, k = 1.9, 0.075
    say(c, 0.9, 5.65, "SPF", pos="center")
    say(c, x0, 5.65, "goes through", UVB, "right")
    say(c, x0 + 100 * k, 5.65, "stopped", CREAM, "left")
    say(c, 9.7, 5.65, "through", UVB, "right")
    say(c, 11.6, 5.65, "stopped", CREAM, "right")
    for i, n in enumerate(LABELS):
        y, p = 4.85 - 0.92 * i, 100 / n
        say(c, 0.9, y, str(n))
        quad(c, x0, y - 0.28, x0 + k * p, y + 0.28, fill=UVB, colour=UVB)
        quad(c, x0 + k * p, y - 0.28, x0 + 100 * k, y + 0.28, fill=tint(CREAM, 0.75), colour=CREAM)
        say(c, 9.7, y, rf"{p:.1f}\%", pos="right")
        say(c, 11.6, y, rf"{100 - p:.1f}\%", pos="right")
