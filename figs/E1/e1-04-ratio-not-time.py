"""E1, Chapter 4, fig:sun-ratio. One hour in the morning and one hour at noon: the same time, another dose, with and without a film for 30."""

from _e1_04 import CREAM, UVB, dose, lines, page, quad, say, tint

from chb.figlib import FULL, figure

EARLY, NOON = dose(8, 9), dose(12, 13)
assert round(EARLY, 1) == 4.9 and round(NOON, 1) == 10.3 and round(NOON / EARLY, 1) == 2.1
assert round(NOON / 30, 2) == 0.34 and round(EARLY / 30, 2) == 0.16


@figure("e1-04-ratio-not-time", size=(FULL, 2.3), kind="graph",
        alt="Bars for the dose of one hour on a clear day in June, in units of the UV index times one hour. From 8 to 9 it is 4.9 on bare skin, and from 12 to 13 it is 10.3. A film that is truly "
            "30 lets 0.16 and 0.34 of these through.")
def ratio(c):
    page(c, FULL, 2.3)
    x0, k = 3.2, 0.72
    say(c, 0.2, 5.5, "dose of one hour in June, UV index times hours", pos="right")
    for y, a, b, v in ((4.2, "8 to 9 o'clock", "one hour", EARLY), (1.9, "12 to 13 o'clock", "one hour", NOON)):
        lines(c, 0.2, y + 0.2, (a, b), pos="right")
        quad(c, x0, y + 0.08, x0 + k * v, y + 0.6, fill=tint(UVB, 0.5), colour=UVB)
        say(c, x0 + k * v + 0.15, y + 0.34, f"{v:.1f} bare", pos="right")
        quad(c, x0, y - 0.6, x0 + k * v / 30, y - 0.08, fill=tint(CREAM, 0.3), colour=CREAM)
        say(c, x0 + k * v / 30 + 0.15, y - 0.34, f"{v / 30:.2f} through a film for 30", pos="right")
    say(c, 0.2, 0.45, "The time is equal, and the dose is not. The film divides both by 30.", "accent", "right")
