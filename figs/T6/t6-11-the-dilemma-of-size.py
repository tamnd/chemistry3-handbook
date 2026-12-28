"""T6, Chapter 11, section 1. Length and loss of pressure for one task. The moving figure hangs on this one."""

# names
from _t6 import curve, mark, page, plot, says, words
from _t6_09 import CLAY
from _t6_11 import GAS, length, loss

from chb.figlib import FULL, figure
# end

H = 3.05


@figure("t6-11-the-dilemma-of-size", size=(FULL, H), kind="graph",
        alt="Two curves against the width of the grain from 0.3 to 8 millimetres. The length of the bed rises nearly in a straight line, from 2.7 metres at 0.3 millimetres to 7.5 at 1, 22 at 3 and 43 at 6 millimetres. The loss of pressure falls steeply from 94 kilopascals at 1 millimetre to 54 at 3, 44 at 6 and 42 at 8, and hardly falls any more.")
def way(c):
    page(c, FULL, H)
    box = (1.6, 1.85, 11.6, 6.55)
    at = plot(c, box, (0, 8), (0, 60), (0, 1, 2, 3, 4, 5, 6, 7, 8), (0, 20, 40, 60), "width of the grain in mm", "metres of bed", grid=True)
    up = plot(c, box, (0, 8), (0, 300), (), ())
    for v in (0, 100, 200, 300):
        x, y = up(8, v)
        words(c, x + 0.3, y, str(v), pos="right", colour=GAS)
    words(c, 13.2, 7.13, "loss of pressure in kPa", pos="left", colour=GAS)
    curve(c, at, length, 0.05, 8, colour=CLAY, width=2.4)
    curve(c, up, loss, 0.30, 8, colour=GAS, width=2.4)
    for d in (1, 3, 6):
        mark(c, *at(d, length(d)), colour=CLAY)
        mark(c, *up(d, loss(d)), colour=GAS)
    x, y = up(1, loss(1))
    words(c, x + 0.15, y + 0.12, "94 kPa", pos="right", colour=GAS)
    x, y = up(3, loss(3))
    words(c, x, y - 0.35, "54 kPa", colour=GAS)
    x, y = up(6, loss(6))
    words(c, x, y - 0.35, "44 kPa", colour=GAS)
    for d, t in ((1, "7.5 m"), (3, "22 m"), (6, "43 m")):
        x, y = at(d, length(d))
        words(c, x + (0.12 if d == 1 else -0.12), y + (-0.22 if d == 1 else 0.25), t, pos="right" if d == 1 else "left", colour=CLAY)
    says(c, 13.35, 0.4, "computed, for the model grain in a gas at 0.5 m/s, conversion 0.8")
