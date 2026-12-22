"""F3, Chapter 12, fig:awt-data-histogram-rivers. All 4791 deltas of the rivers in classes of 10 permil, cut at the meridian of 100 degrees west."""

from _f3_12 import HEAVY, LIGHT, tint
from _f3_12_rivers import BY, STATIONS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def longitude(s):
    return float(STATIONS[s]["longitude"])


EAST = [h for s, r in BY.items() if longitude(s) < 100 for _, h, _ in r]
WEST = [h for s, r in BY.items() if longitude(s) >= 100 for _, h, _ in r]
LOW = range(-200, 20, 10)


def count(v):
    return [sum(k <= x < k + 10 for x in v) for k in LOW]


ALL = [a + b for a, b in zip(count(EAST), count(WEST), strict=True)]
assert (len(EAST), len(WEST), sum(ALL)) == (2485, 2306, 4791)
assert (sorted(EAST)[1242], (sorted(WEST)[1152] + sorted(WEST)[1153]) / 2) == (-43.9, -100.4)
assert max(ALL) == ALL[15] == 507 and ALL[7] == 343 and ALL[10] == 232


@figure("f3-12-data-histogram-rivers", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Columns for the counts of delta values in classes of 10 permil from minus 200 to 20. The whole has a hill at minus 130, a low place at "
            "minus 100 and a higher hill at minus 50. The part of the places west of 100 degrees is dark and makes most of the first hill. The part "
            "of the east is pale and makes most of the second.")
def data_histogram_rivers(c):
    f = ph.Frame(c, (-205, 25), (0, 560))
    f.axes("", "", xticks=(-200, -150, -100, -50, 0), yticks=(0, 100, 200, 300, 400, 500), over=(0, 0))
    c.text(f(-205, 600), "samples", pos="right", gap=0)
    c.text(f(25, -100), "$\\delta$ of hydrogen in ‰", pos="left", gap=0)
    for k, e, w in zip(LOW, count(EAST), count(WEST), strict=True):
        if w:
            c.polygon([f(k, 0), f(k + 10, 0), f(k + 10, w), f(k, w)], fill=LIGHT, color="#FFFFFF", width=0.5)
        if e:
            c.polygon([f(k, w), f(k + 10, w), f(k + 10, w + e), f(k, w + e)], fill=tint(HEAVY, 0.55), color="#FFFFFF", width=0.5)
    c.text(f(-190, 400), "west of 100°", pos="right", gap=0, color=LIGHT)
    c.text(f(-95, 480), "east of 100°", pos="right", gap=0, color=HEAVY)
