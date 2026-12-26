"""B2, Chapter 7, fig:cit-problem-tap. The speed of an enzyme of the sugar road with little and with much citrate, invented."""

from _b2_07 import FULL, LABEL, Frame, figure, page, say

H = 2.7


@figure("b2-07-problem-citrate-tap", size=(FULL, H), kind="graph",
        alt="Speed in percent of the highest against sugar phosphate from 0 to 5 millimole per litre. The curve with little citrate reaches 80 at 1. The curve with much citrate reaches 31 at 1 and 80 at 3.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 5), (0, 100), (1.5, 1.15, 12.4, 5.75))
    f.axes(range(6), (0, 20, 40, 60, 80, 100), "sugar phosphate, mmol/L", "speed, percent of the highest")
    for k, ink, dash in ((0.5, "ink", "solid"), (1.5, LABEL, "dashed")):
        c.path([f(s / 20, 100 * (s / 20) ** 2 / (k * k + (s / 20) ** 2)) for s in range(101)], color=ink, width=1.9, dash=dash)
    say(c, *f(0.95, 88), "little citrate", "left")
    say(c, *f(2.35, 60), "much citrate", "right", LABEL)
    say(c, 12.6, 6.35, "invented for this page", "left", "mutedtext")
