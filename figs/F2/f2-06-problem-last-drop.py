"""F2, Chapter 6, fig:bat-last-drop. The flask of exr:bat-last-drop on its plate: the heat has one narrow way in, through 5 square centimetres of glass."""

from _f2_06 import HOT, heater_plate, hung

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-problem-last-drop", size=(FULL * 0.62, 2.4), kind="drawing",
        alt="A round flask with a little water stands on a plate. It touches the plate with a small spot, and the arrows for the heat go up through this spot only. The spot has an area of 5 square centimetres.")
def drop(c):
    c.view(-9, 15, -3.0, 11.4)
    heater_plate(c, 0, 0, w=15, h=2.6, on=True)
    hung(c, (0, 0.05), 250, 20, neck=3.0)
    for x in (-1.0, 0.0, 1.0):
        c.arrow((x, -1.1), (x, 1.5), color=HOT, width=2.0)
    c.segment((1.25, 0.1), (6.0, 2.4), width=0.7)
    c.text((6.2, 2.5), "5 cm² touch the plate", pos="right", gap=0, size="small")
