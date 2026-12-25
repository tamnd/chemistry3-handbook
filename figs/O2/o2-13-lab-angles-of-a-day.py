"""O2, Chapter 13, fig:sug-lab-angles. The readings of the table of the data lab, in °S, with the half of the way for each run."""

from _o2_13 import ALPHA, BETA, Frame, page, readings, say

from chb.figlib import FULL, figure

H = 2.75
SHOWN = {"alpha": (1.59, 9.93, 20.63, 39.94, 59.95, 89.84, 120.94, 169.19), "beta": (1.48, 9.91, 19.96, 45.32, 60.04, 90.07, 120.20, 183.95)}


@figure("o2-13-lab-angles-of-a-day", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of readings in degrees of the sugar scale against minutes, points only. Eight points of the α run fall from 50 to 26. Eight points of the β run climb from 9 to 23. A dotted line lies at 37.4, half of the way for α, and another at 16.3, half of the way for β.")
def angles(c):
    page(c, FULL, H)
    f = Frame(c, (0.9, 1.05, 12.9, 6.3), (0, 190), (0, 55), range(0, 181, 20), range(0, 51, 10), "minutes", "reading in °S")
    for form, colour, start, low in (("alpha", ALPHA, 50.95, -2.5), ("beta", BETA, 8.53, -2.4)):
        times, values, end = readings(form)
        half = (start + end) / 2
        c.segment(f(0, half), f(190, half), color=colour, width=1.1, dash="dotted")
        say(c, *f(188, half + low), "half of the way", colour, "left")
        table = dict(zip(times, values, strict=True))
        for t in SHOWN[form]:
            c.circle(f(t, table[t]), 0.1, color=colour, width=0.9, fill=colour if form == "alpha" else "white")
        say(c, *f(12, 52 if form == "alpha" else 5), "α put in" if form == "alpha" else "β put in", colour, "right")
