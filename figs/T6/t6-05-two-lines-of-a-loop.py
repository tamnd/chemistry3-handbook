"""T6, Chapter 5, fig:hys-two-lines-of-a-loop. A feed with a rise of only 30 K: one S and two lines, without and with an exchanger."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_05 import COLD, HOT, RIDGE, ess, heats, hoop, line, made, same, states, tag

from chb.figlib import FULL, figure

same(states(300, rise=30)[0], 300.3, 1)
assert len(states(300, rise=30)) == 1
for t in (COLD, RIDGE, HOT):
    assert abs(made(t, rise=30) - 0.25 * (t - 300)) < 1e-6


@figure("t6-05-two-lines-of-a-loop", size=(FULL, 3.0), kind="graph",
        alt="A low red S with its roof at 30 kelvins. A steep blue wavy line from 300 kelvins meets it once at the foot. A flat "
            "blue wavy line from the same point meets it three times, at 301, 343 and 419 kelvins.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.4, 9.6, 6.3), top=36, yy=(0, 10, 20, 30))
    ess(c, at, 290, 440, rise=30)
    line(c, at, 300, high=34.5, slope=1)
    line(c, at, 300, high=32.5, slope=0.25)
    for t in (COLD, RIDGE, HOT):
        hoop(c, at(t, 0.25 * (t - 300)))
    tag(c, at(331, 30), ["without", "exchanger"], dx=0.45, dy=0.2, pos="right", colour=REMOVED)
    tag(c, at(405, 26.2), ["with", "exchanger"], dx=0.35, dy=-0.55, colour=REMOVED)
    words(c, 9.9, at(440, 29.8)[1], "heat made", pos="right", colour=MADE)
    words(c, 9.9, 3.5, ["The S is the same.", "The flat line", "meets it three times."], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed, an invented tank")
