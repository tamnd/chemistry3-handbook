"""Q1, Chapter 5, fig:hat-data-lab-lines-plot. The empty frame for the constants of the data lab. No point is drawn: the points are the work of the reader."""

from _q1_05 import HEAVY, MOST, SEEN, frame, page

from chb.figlib import figure

H = 2.5
_all = [1e7 / (nm * (1 / 4 - 1 / n ** 2)) for lines in (SEEN, HEAVY) for n, nm in lines.items()]
assert 109675 < min(_all) and max(_all) < 109712


@figure("q1-05-data-lab-lines-plot", size=(MOST, H), kind="graph",
        alt="An empty frame. Across, n with the values 3, 4, 5 and 6. Up, the constant R from 109,670 to 109,720 per centimetre, with a line for each ten.")
def empty(c):
    page(c, MOST, H)
    f = frame(c, (2.5, 6.5), (109670, 109720), (2.0, 0.9, 10.4, 5.3))
    ticks = range(109670, 109721, 10)
    f.axes("n", "R", "", "cm^{-1}", xticks=(3, 4, 5, 6), yticks=ticks, yticklabels=[f"{t // 1000}{{,}}{t % 1000}" for t in ticks], over=(0.25, 0.3))
