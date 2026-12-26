"""A3, Chapter 9, fig:clm-oven. One temperature, and an oven that gets warmer."""

from _a3_09 import DISTURB, FIRST, SECOND, hills, model, page, plot, spot, words
from chb.figlib import FULL, figure

H = 3.5


@figure("a3-09-warm-the-oven", size=(FULL, H), kind="graph",
        alt="Two traces of the same six substances against the time. At one temperature the first three stand close together at the beginning and "
            "the last two are wide and low. In an oven that gets warmer all six are narrow and stand at about equal distances, and a dashed line "
            "shows the rising temperature.")
def draw(c):
    page(c, FULL, H)
    for k, name in enumerate(("one temperature", "warmer and warmer")):
        y = 5.25 - 3.85 * k
        f = plot(c, (0.8, y, 12.9, y + 2.7), (0, 30), (0, 1.2), range(0, 31, 5), x="minutes" if k else "")
        if k == 0:
            ts = (1.6, 1.85, 2.2, 4.6, 11.5, 25.5)
            peaks = [(t, 0.012 * t + 0.03, 0.052 / (0.012 * t + 0.03) / 1.1, 0, (FIRST, SECOND)[j % 2]) for j, t in enumerate(ts)]
            c.path(f.pts([0, 29], [0.62, 0.62]), color=DISTURB, width=1.3, dash="dashed")
            words(c, *spot(f, 28.8, 0.72), "temperature", DISTURB, "left")
        else:
            peaks = [(t, 0.09, 0.8, 0, (FIRST, SECOND)[j % 2]) for j, t in enumerate((1.8, 3.4, 5.4, 8.6, 12.3, 16.0))]
            c.path(f.pts([0, 2, 17, 29], [0.3, 0.3, 1.05, 1.05]), color=DISTURB, width=1.3, dash="dashed")
            words(c, *spot(f, 28.8, 1.15), "temperature", DISTURB, "left")
        hills(c, f, (0, 30), [(p[0], p[1], min(p[2], 1.0), 0, p[4]) for p in peaks], width=1.1)
        words(c, 1.0, y + 3.05, name, pos="right")
    model(c, 12.9, 8.35)
