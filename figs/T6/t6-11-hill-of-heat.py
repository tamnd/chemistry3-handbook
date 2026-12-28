"""T6, Chapter 11, section 4. The temperature along the tube for four walls. The moving figure hangs on this one."""

# names
from _t6 import MADE, REMOVED, TANK, TUBE, mark, page, plot, says, words
from _t6_09 import same
from _t6_11 import hill, top

from chb.figlib import FULL, figure
# end

H = 3.05


@figure("t6-11-hill-of-heat", size=(FULL, H), kind="graph",
        alt="The temperature in the model tube against the time that the gas has been in it, for walls at 335, 340, 345 and 350 kelvin. The hills are 5, 9, 23 and 101 kelvin high. The first three are low waves with their top near 35 seconds. The last is a steep peak at 18 seconds with 451 kelvin.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.7, 10.4, 6.6), (0, 100), (320, 460), (0, 20, 40, 60, 80, 100), (320, 340, 360, 380, 400, 420, 440, 460), "seconds in the tube", "temperature in K", grid=True)
    for wall, colour in ((335, REMOVED), (340, TANK), (345, TUBE), (350, MADE)):
        rows = hill(wall)
        c.path([at(s, t) for s, t, _ in rows[::8]], color=colour, width=2.2)
        h, s = top(wall)
        mark(c, *at(s, wall + h), colour=colour)
    words(c, *at(20.5, 446), "wall at 350 K: hill 101 K", pos="right", colour=MADE)
    words(c, *at(40, 376), "345 K: 23 K", pos="right", colour=TUBE)
    words(c, *at(26.3, 354.6), "340 K: 9 K", colour=TANK)
    words(c, *at(36, 331), "335 K: 5 K", colour=REMOVED)
    same(top(350)[0] - top(335)[0], 96, 0)
    words(c, 12.0, 4.6, ["The wall gets", "15 K warmer,", "and the hill", "grows by 96 K."])
    says(c, 13.35, 0.4, "computed, for a model reaction")
