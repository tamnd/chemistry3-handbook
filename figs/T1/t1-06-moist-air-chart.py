"""T1, Chapter 6, Section 6. The chart of moist air at 101.3 kPa, large enough to read, with three states."""

from _t1 import page
from _t1_06 import BACK, WARM, at_percent, chart, dot, words

from chb.figlib import FULL, figure

H = 3.6
STATES = ((25, 60, "a summer day", (0.12, -0.28), "right"), (25, 95, "a bathroom", (0.15, 0.0), "right"), (0, 80, "a winter street", (0.2, -0.08), "right"))


@figure("t1-06-moist-air-chart", size=(FULL, H), kind="graph",
        alt="The chart of moist air from 0 to 40 degrees Celsius and from 0 to 30 grams of water for 1 kilogram of dry air, with the lines of 100, 90, 70, 50, 30 and 10 percent. A summer day lies at 25 degrees and 11.9 grams, a bathroom after a shower at 25 degrees and 19.0 grams, a winter street at 0 degrees and 3.0 grams.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.45, 1.35, 12.3, 8.05), (100, 90, 70, 50, 30, 10), yticks=range(0, 31, 5), xticks=range(0, 41, 5))
    for t in range(0, 41, 5):
        c.segment(at(t, 0), at(t, 30), color="light", width=0.5, layer=BACK)
    for w in range(5, 31, 5):
        c.segment(at(0, w), at(40, w), color="light", width=0.5, layer=BACK)
    for t, percent, name, (dx, dy), pos in STATES:
        p = at(t, at_percent(t, percent))
        dot(c, p, WARM, 0.1)
        words(c, p[0] + dx, p[1] + dy, name, pos=pos, gap=1, halo=True)
    words(c, *at(8, 20), ["mist and drops"], colour="mutedtext")
    assert [round(at_percent(t, f), 1) for t, f, *_ in STATES] == [11.9, 19.0, 3.0]
