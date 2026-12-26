"""T1, Chapter 6, for a problem. The road of the air through a dryer on a chart that goes to 60 °C."""

from _t1 import page
from _t1_06 import BACK, ENERGY, at_percent, chart, dot, words

from chb.figlib import FULL, figure

H = 3.6
A, B, C, D = (20, 7.3), (60, 7.3), (32, 18.4), (15, at_percent(15, 100))
assert abs(at_percent(20, 50) - 7.3) < 0.05 and round(D[1], 1) == 10.6


@figure("t1-06-problem-chart-of-a-dryer", size=(FULL, H), kind="graph",
        alt="The chart of moist air from 0 to 60 degrees Celsius with the road of a dryer. It goes from A, 20 degrees and 7.3 grams, level to B at 60 degrees, then up and to the left to C at 32 degrees and 18.4 grams, and then to the line of 100 percent and down along it to D at 15 degrees and 10.6 grams.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.45, 1.35, 12.3, 8.05), (100, 60, 40, 20, 10), t1=60, xticks=range(0, 61, 10), yticks=range(0, 31, 5))
    for t in range(5, 61, 5):
        c.segment(at(t, 0), at(t, 30), color="light", width=0.5, layer=BACK)
    for w in (5, 10, 15, 20, 25, 30):
        c.segment(at(0, w), at(60, w), color="light", width=0.5, layer=BACK)
    road = dict(color=ENERGY, width=2.2, arrow="->")
    lo, hi = 0.0, 40.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at_percent(mid, 100) < C[1] else (lo, mid)
    c.path([at(*A), at(*B)], **road)
    c.path([at(*B), at(*C)], **road)
    c.path([at(*C), at(lo, C[1]), *(at(lo - (lo - 15) * k / 30, at_percent(lo - (lo - 15) * k / 30, 100)) for k in range(1, 31))], **road)
    for name, p, dx, dy in (("A", A, 0.05, -0.48), ("B", B, -0.05, -0.48), ("C", C, 0.25, 0.32), ("D", D, 0.35, -0.2)):
        q = at(*p)
        dot(c, q)
        words(c, q[0] + dx, q[1] + dy, name, size="large", halo=True)
