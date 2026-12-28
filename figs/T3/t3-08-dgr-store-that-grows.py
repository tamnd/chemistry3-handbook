"""T3, Chapter 8, fig:dgr-dgr-store-that-grows. The store for one kilogram a day over two years, for three half-lives."""

from _t3 import RIGHT, ROUND, WRONG, page, says, words
from _t3_03 import Paper
from _t3_08 import YEAR, store

from chb.figlib import FULL, figure


@figure("t3-08-dgr-store-that-grows", size=(FULL, 3.4), kind="graph",
        alt="Three curves over two years with one kilogram a day. With a half-life of 5 days the store is flat at 7 kilograms after "
            "a few weeks. With 28 days it comes to 40. With 180 days it is at 244 after two years and still rising to 260.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (1.5, 9.7), (1.65, 7.6), (0, 24), (0, 300))
    f.bottom([0, 6, 12, 18, 24], "months")
    f.left([0, 50, 100, 150, 200, 250, 300], "store in kg, for 1 kg a day", grid=True)
    for half, ink, dash, dy in ((180, WRONG, "solid", 0), (28, ROUND, "dashed", 0.05), (5, RIGHT, "solid", 0.05)):
        pts = [f.at(0.2 * i, store(1, half, 0.2 * i * YEAR / 12)) for i in range(121)]
        c.path(pts, color=ink, width=2, dash=dash)
        words(c, 9.85, pts[-1][1] + dy, f"{half} days: {store(1, half, 2 * YEAR):.0f} kg", pos="right", colour=ink)
    assert round(store(1, 180, 2 * YEAR)) == 244
    end = f.at(0, store(1, 180))[1]
    c.segment((1.5, end), (9.7, end), color=WRONG, width=0.8, dash="dotted")
    words(c, 9.85, end + 0.12, "in the end: 260 kg", pos="right", colour="mutedtext")
    words(c, 9.85, 7.9, "half-life: after 2 years", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed for a steady input")
