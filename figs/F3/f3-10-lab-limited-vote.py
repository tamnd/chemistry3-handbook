"""F3, Chapter 10, fig:odd-lab-limited-vote. The flour with borders at 1.5 widths: what lies outside is pulled to the border."""

from _f3_10 import FAR, FLOUR, MID, READ, mad, median, piles
from _f3_10_lab import REACH, ROUNDS, pulled

from chb.figlib import FULL, figure


@figure("f3-10-lab-limited-vote", size=(FULL, 3.1), kind="graph",
        alt="Two rows of dots over a line from 2 to 6 micrograms of copper per gram. Above, the flour as it is, with two borders at 2.60 and 4.17, "
            "1.5 widths from the median 3.385. Seven values lie outside: five below, the 5.28 and the 28.95, which is off the scale. "
            "Below, these seven stand on the borders, and the mean of the new row is 3.255.")
def limited_vote(c):
    m, s = median(FLOUR), 1.4826 * mad(FLOUR)
    low, high = m - REACH * s, m + REACH * s
    assert (round(low, 2), round(high, 2)) == (2.60, 4.17) and round(ROUNDS[1], 3) == 3.255
    out = [v for v in FLOUR if not low <= v <= high]
    assert len(out) == 7 and sorted(out) == [2.2, 2.2, 2.4, 2.4, 2.5, 5.28, 28.95]

    def x(v):
        return 3.0 * (v - 2)
    for row, values in enumerate((FLOUR, pulled(FLOUR, m, s))):
        y = 3.0 - 3.0 * row
        c.segment((x(2), y), (x(6), y), width=0.6)
        for t in (2, 3, 4, 5, 6):
            c.tick((x(t), y))
            c.label((x(t), y), str(t), pos="below", size="footnotesize", tick=True)
        for b in (low, high):
            c.segment((x(b), y), (x(b), y + 1.9), color="muted", width=0.8, dash="dashed")
        shown = [0.1 * round(v / 0.1) if low < v < high else v for v in values if v < 28]
        for v, k in piles(shown):
            c.point((x(v), y + 0.17 + 0.29 * k), color=READ if low < v < high else FAR, r=2.8)
        mid = m if row == 0 else ROUNDS[1]
        c.arrow((x(mid), y - 0.95), (x(mid), y - 0.08), color=MID, width=1.0)
        c.text((x(mid), y - 0.85), "median 3.385" if row == 0 else "new mean 3.255", pos="right", color=MID, gap=5)
    c.text((x(4.17), 4.65), "border", pos="right", color="muted", gap=4)
    c.arrow((x(5.6), 3.45), (x(6.0), 3.45), color=FAR, width=1.0)
    c.label((x(5.6), 3.45), "28.95", pos="above", color=FAR, gap=3)
    c.text((x(6), -1.3), "copper in µg/g", pos="left", gap=0)
