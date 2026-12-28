"""T6, Chapter 5, fig:hys-start-needs-a-push. The road from cold to hot, as the space between the line and the S."""

from _t6 import BACK, GREY, MADE, REMOVED, page, says, tint, words
from _t6_05 import COLD, HOT, RIDGE, ess, heats, hoop, line, made, tag

from chb.figlib import FULL, figure


@figure("t6-05-start-needs-a-push", size=(FULL, 3.1), kind="graph",
        alt="The red S and the blue wavy line. The space between them from 301 to 343 kelvins is pale blue: here heat must come "
            "from outside. From 343 to 419 kelvins the space is pale red: here the tank climbs on its own.")
def views(c):
    page(c, FULL, 3.1)
    at = heats(c, (1.5, 1.4, 9.6, 6.6))
    for a, b, ink in ((COLD, RIDGE, REMOVED), (RIDGE, HOT, MADE)):
        u = [a + (b - a) * i / 80 for i in range(81)]
        c.path([at(t, t - 300) for t in u] + [at(t, made(t)) for t in u[::-1]], closed=True, color=None, width=0, fill=tint(ink, 0.72), layer=BACK)
    ess(c, at, 290, 440)
    line(c, at, 300, high=127)
    for t in (COLD, RIDGE, HOT):
        hoop(c, at(t, t - 300))
    c.arrow(at(312, 58), at(322, 19), color=GREY, width=1.0)
    tag(c, at(312, 71), ["heat from", "outside"], colour=REMOVED)
    tag(c, at(341, 100), ["it climbs", "on its own"], colour=MADE)
    c.arrow(at(350, 88), at(364, 78), color=GREY, width=1.0)
    tag(c, at(RIDGE, 42.5), "the ridge, 343 K", dx=0.35, dy=-0.4, pos="right")
    words(c, 9.9, at(440, 117)[1], "heat made", pos="right", colour=MADE)
    words(c, 9.9, at(440, 128)[1], "heat removed", pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
