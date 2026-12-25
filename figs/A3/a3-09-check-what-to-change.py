"""A3, Chapter 9, fig:clm-check-change. A bad pair in two columns."""

from _a3_09 import FIRST, GREY, SECOND, hills, model, page, pl, plot, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-check-what-to-change", size=(FULL, H), kind="graph",
        alt="Two traces against the time from 0 to 14 minutes. In column A a hump stands at 1.5 minutes and two peaks that overlap stand close "
            "behind it, at 1.80 and 1.87 minutes. In column B the hump stands at 1.5 and two peaks that overlap come at 12.0 and 12.4 minutes.")
def draw(c):
    page(c, FULL, H)
    for k, (name, a, b, s) in enumerate((("column A", 1.95, 2.03, 0.026), ("column B", 12.0, 12.4, 0.125))):
        y = 4.35 - 2.75 * k
        f = plot(c, (2.2, y, 8.9, y + 2.0), (0, 14), (0, 1.25), range(0, 15, 2), x="minutes" if k else "")
        peaks = [(a, s, 1, 0, FIRST), (b, s * 1.02, 0.9, 0, SECOND)]
        hills(c, f, (0, 14), [(1.5, 0.045, 0.3, 0, GREY), *peaks], width=1.1)
        m, w = (a + b) / 2, 5 * (b - a)
        g = pl.Frame(c, (m - w / 2, m + w / 2), (0, 1.25), box=(9.6, y, 13.1, y + 2.0))
        hills(c, g, (m - w / 2, m + w / 2), peaks, width=1.3)
        words(c, 0.2, y + 1.0, name, pos="right")
    words(c, 11.35, 6.75, "the pair, enlarged", "mutedtext")
    model(c, 8.9, 6.75)
