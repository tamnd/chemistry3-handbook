"""T2, Chapter 4, fig:mfx-life-of-a-drop. The life of a cold drop at 20 °C against its first width, for three moistures, on axes in powers of ten. On screen the interactive mfx-life-of-a-drop."""

from _t2 import BACK, GREY, HEAT, MARK, MOLECULES, WATER, page, says, tint, words
from _t2_04 import graph, life, math

from chb.figlib import FULL, figure


@figure("t2-04-life-of-a-drop", size=(FULL, 3.2), kind="graph",
        alt="Three parallel rising lines on axes in powers of ten. Ten times the width is a hundred times the life. At 50 percent a "
            "drop of 10 micrometres lives 0.2 seconds, one of 0.1 millimetres 18 seconds and one of 1 millimetre 30 minutes.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.7, 1.5, 9.6, 7.1), (-5, -2.5), (-1.5, 5.5), [], [], "first width of the drop", "life")
    for k, name in ((-5, "10 µm"), (-4, "0.1 mm"), (-3, "1 mm")):
        c.segment(g(k, -1.5), g(k, 5.5), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.15, name)
    for s, name in ((0.1, "0.1 s"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day")):
        y = math.log10(s)
        c.segment(g(-5, y), g(-2.5, y), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, 1.6, g(0, y)[1], name, pos="left")
    for m, colour, y in ((0.9, WATER, 6.2), (0.5, MOLECULES, 5.5), (0.3, HEAT, 4.8)):
        c.path([g(k, math.log10(life(10**k, m))) for k in (-5, -2.5)], color=colour, width=2.0)
        c.segment((10.0, y), (10.7, y), color=colour, width=2.0)
        words(c, 10.9, y, f"{round(100 * m)} percent", pos="right", colour=colour)
    for k in (-5, -4, -3):
        c.circle(g(k, math.log10(life(10.0**k))), 0.1, fill=MOLECULES, color=MOLECULES, layer=MARK)
    words(c, *g(-4.9, -1.0), "0.2 s", pos="right", colour=MOLECULES)
    words(c, *g(-3.92, 0.85), "18 s", pos="right", colour=MOLECULES)
    words(c, *g(-2.92, 2.85), "30 min", pos="right", colour=MOLECULES)
    words(c, 10.0, 6.9, "the air has", pos="right")
    says(c, 13.2, 0.4, "computed")
