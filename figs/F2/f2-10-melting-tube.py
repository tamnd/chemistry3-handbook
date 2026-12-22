"""F2, Chapter 10, fig:mel-tube. The thin tube at the bulb of a thermometer, in its real proportions, with a match beside it."""

from _f2_10 import thermometer, tube, words

from chb.figlib import figure, tint
from chb.figlib import physics as ph

WOOD, HEAD = "#C9A26B", "#A8322A"


@figure("f2-10-melting-tube", size=(4.4, 2.7), kind="drawing",
        alt="A thin glass tube, closed at its lower end, stands beside the bulb of a thermometer. It is 1 millimetre wide inside, and 3 millimetres of white powder lie at its "
            "end, at the height of the middle of the bulb. A match beside it is thicker than the tube.")
def melting_tube(c):
    c.view(-9.5, 11.5, -3.0, 12.0)
    thermometer(c, -3.4, 1.6, 10.0, 8.0, r=1.5, bulb=2.1)
    tube(c, 0, 0, "dry", long=11.4, seed=6, top=False, wall=0.25)
    c.path([(4.3, -1.0), (6.3, -1.0), (6.3, 8.2), (4.3, 8.2)], closed=True, fill=tint(WOOD, 0.45), color=WOOD, width=0.9)
    c.path([(4.1, 8.0), (4.0, 9.6), (4.6, 11.1), (5.3, 11.5), (6.0, 11.1), (6.6, 9.6), (6.5, 8.0)], closed=True, smooth=True, fill=tint(HEAD, 0.25), color=HEAD, width=0.9)
    ph.dimension(c, (0.75, 0.0), (0.75, 3.0), None, offset=-0.9)
    c.text((1.95, 1.5), "3 mm", pos="right", gap=1, size="small")
    ph.dimension(c, (-0.5, -0.25), (0.5, -0.25), None, offset=-0.8)
    c.text((0, -1.5), "1 mm", pos="below", gap=2, size="small")
    words(c, 6.9, 3.6, ["a match,", "2 mm thick"], 1.1)
    words(c, -5.9, 2.2, ["bulb of the", "thermometer"], 1.1, pos="left")
