"""T6, Chapter 11, section 4. The three temperatures of a published model of a methanation tube."""

# names
from _t6 import MADE, REAL, REMOVED, page, rect, says, tint, words

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("t6-11-methane-tube", size=(FULL, H), kind="graph",
        alt="A line of temperature from 200 to 800 degrees Celsius with three marks: the coolant at 280, the limit that the authors set at 550, and the top of the hill at 692. The hill is 142 above the limit and 412 above the coolant. A bar of 48 to each side of 692 shows the largest error of the model against a measured tube.")
def way(c):
    page(c, FULL, H)
    x0, x1, y = 1.0, 12.6, 2.6

    def at(t):
        return x0 + (x1 - x0) * (t - 200) / 600

    c.arrow((x0 - 0.2, y), (x1 + 0.5, y), width=1.4)
    for t in range(200, 801, 100):
        c.segment((at(t), y - 0.1), (at(t), y + 0.1), width=1.0)
        words(c, at(t), y - 0.42, str(t))
    words(c, x1 + 0.4, y - 0.95, "temperature in °C", pos="left", colour="mutedtext")
    for t, colour, lines, h in ((280, REMOVED, ["coolant", "280"], 0.9), (550, REAL, ["limit of the", "authors: 550"], 0.9), (692, MADE, ["top of the", "hill: 692"], 2.1)):
        c.segment((at(t), y), (at(t), y + h), color=colour, width=2.0)
        words(c, at(t), y + h + 0.5, lines, colour=colour)
    rect(c, at(692 - 48), y + 0.2, at(692 + 48), y + 0.55, colour=MADE, width=1.0, fill=tint(MADE, 0.8))
    words(c, at(692 + 48) + 0.1, y + 0.38, "± 48", pos="right", colour=MADE)
    c.path([(at(550) + 0.08, y + 1.0), (at(692) - 0.08, y + 1.0)], color=MADE, width=1.2, arrow="<->")
    words(c, at(632), y + 1.25, "142", colour=MADE)
    says(c, 13.35, 0.4, "computed by Percivale and others")
