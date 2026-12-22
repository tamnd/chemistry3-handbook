"""F1, Chapter 6, fig:var-bubble-saves. The full bottle and one with a bubble of air, both at 35 degrees Celsius."""

from _f1_06 import CLOSED, HOLD_V, RHO_T, bottle

from chb.figlib import FULL, figure

AIR = 1000 - 970 * RHO_T[25] / RHO_T[35]                      # mL that are left of 30 mL
BAR = 30 / AIR * 308.15 / 298.15
assert round(AIR, 1) == 27.1 and round(BAR, 2) == 1.15 and round(CLOSED[35]) == 70


@figure("f1-06-bubble-saves", size=(FULL, 2.3), kind="drawing",
        alt="Two steel bottles, cut open, both at 35 degrees Celsius. The left one is full of water to the cap, and its pressure is 70 "
            "bar. The right one has air in its neck. The water has risen a little from its level at 25 degrees, the air has become "
            "smaller, from 30 to 27 millilitres, and the pressure is 1.15 bar.")
def bubble_saves(c):
    c.segment((-0.2, 0), (14.6, 0), color="muted", width=0.8)
    bottle(c, 2.2)
    bottle(c, 8.6, level=3.77)
    for x, words in ((2.2, "70 bar"), (8.6, "1.15 bar")):
        c.text((x, 1.7), words, pos="center", color=HOLD_V if x < 5 else "ink")
    c.text((3.75, 1.7), "no air", pos="right", gap=0)
    c.segment((8.1, 3.58), (9.1, 3.58), width=0.8, dash="dashed")
    for y, tip, words in ((4.2, (8.8, 4.05), "air, 27 mL"), (3.3, (9.13, 3.56), "level at 25 °C, with 30 mL of air")):
        c.segment((10.3, y), tip, width=0.7)
        c.text((10.4, y), words, pos="right", gap=0)
