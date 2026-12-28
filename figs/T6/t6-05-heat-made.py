"""T6, Chapter 5, fig:hys-heat-made. The heat that the reaction makes in the tank, against the temperature: a long S."""

from _t6 import MADE, mark, page, says, words
from _t6_05 import ess, heats, made, same, tag

from chb.figlib import FULL, figure


@figure("t6-05-heat-made", size=(FULL, 2.9), kind="graph",
        alt="A graph of the heat made against the temperature of the tank from 290 to 440 kelvins. The red curve is a long S. It is "
            "nearly flat up to 320 kelvins, climbs steeply around 350 kelvins, where it has 60, and gets flat again near 120. The "
            "right axis has the conversion from 0 to 1.")
def views(c):
    page(c, FULL, 2.9)
    at = heats(c, (1.5, 1.4, 9.6, 6.1))
    ess(c, at, 290, 440)
    for t, v in ((320, 8.5), (350, 60.0), (380, 107.7)):
        same(made(t), v, 1)
        mark(c, *at(t, made(t)), MADE)
    tag(c, at(320, 8.5), "8.5", dy=0.35, colour=MADE)
    tag(c, at(350, 60), "60", dx=-0.15, pos="left", colour=MADE)
    tag(c, at(380, 107.7), "108", dx=0.1, dy=-0.25, pos="right", colour=MADE)
    c.path([(9.6, 1.4), (9.6, at(290, 120)[1] + 0.15)], width=1.0)
    for x in (0.25, 0.5, 0.75, 1):
        y = at(290, 120 * x)[1]
        c.segment((9.6, y), (9.68, y), width=0.8)
        words(c, 9.72, y, f"{x:g}", pos="right", gap=1.5)
    words(c, 9.6, 6.68, "conversion", colour="mutedtext")
    words(c, 11.0, 5.4, ["nearly", "all of A"], pos="right", colour=MADE)
    words(c, 11.0, 3.75, ["half of A", "at 350 K"], pos="right", colour=MADE)
    words(c, 11.0, 1.95, ["cold: nearly", "nothing"], pos="right", colour=MADE)
    says(c, 13.2, 0.35, "computed, an invented tank")
