"""T6, Chapter 2, fig:rfd-enzyme-data. Run 1003 of data/P4/frere-enzyme: the dye that is left with five chords of 12 seconds, and the rates of runs 1003 and 201 against the mean concentration with the law 33 S/(31 + S)."""

from _t6 import A, GREY, TANK, WRONG, curve, dot, page, plot, rect, says, words
from _t6_02 import chords, dye, eats, enzyme, same

from chb.figlib import FULL, figure


@figure("t6-02-enzyme-data", size=(FULL, 3.5), kind="graph",
        alt="On the left the dye falls from 63.5 to 43 micromol per litre in 60 seconds, with five short straight chords. On the "
            "right five filled dots of run 1003 at high concentration and five filled squares of run 201 at low concentration lie "
            "near a curve that bends toward a level of 33.")
def views(c):
    page(c, FULL, 3.5)
    R = enzyme()
    rows = [p for p in R["1003"] if p[0] <= 60]
    same(rows[0][1], 63.5, 1)
    at = plot(c, (1.3, 1.5, 6.1, 6.7), (0, 64), (40, 66), (0, 12, 24, 36, 48, 60), (40, 50, 60), "time, s", "dye left, µmol/L")
    for i in range(0, 20, 4):
        c.segment(at(*rows[i]), at(*rows[i + 4]), color=WRONG, width=1.2)
    for i, p in enumerate(rows):
        dot(c, *at(*p), r=0.09 if i % 4 == 0 else 0.055, colour="ink" if i % 4 == 0 else GREY)
    words(c, *at(30, 60.5), "run 1003", pos="right")
    at = plot(c, (8.0, 1.5, 12.7, 6.7), (0, 70), (0, 25), (0, 20, 40, 60), (0, 5, 10, 15, 20, 25), "mean dye in the step, µmol/L", "rate, µmol/(L min)")
    curve(c, at, eats, 0, 70, colour=A, width=1.4)
    for s, v in chords(rows):
        dot(c, *at(s, v), colour=WRONG)
    for s, v in chords([p for p in R["201"] if p[0] <= 60]):
        p = at(s, v)
        rect(c, p[0] - 0.08, p[1] - 0.08, p[0] + 0.08, p[1] + 0.08, fill=TANK, colour=TANK)
    words(c, *at(14, 5.3), "run 201", pos="right", colour=TANK)
    words(c, *at(48, 16.5), "run 1003", pos="right", colour=WRONG)
    words(c, *at(26, 18.3), "the law", pos="left", colour=A)
    says(c, 13.2, 0.35, "measured points, fitted law")
