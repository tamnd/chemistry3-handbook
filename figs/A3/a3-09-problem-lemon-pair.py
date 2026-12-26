"""A3, Chapter 9, fig:clm-lemon. Two neighbours with their widths at half height."""

from _a3_09 import FIRST, SECOND, hills, model, page, plot, span, spot, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-problem-lemon-pair", size=(FULL, H), kind="graph",
        alt="Two peaks from 11.9 to 13.1 minutes. The first one has its top at 12.40 minutes and is 0.118 minutes wide at half height. The second "
            "one has its top at 12.65 minutes and is 0.122 minutes wide at half height.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (0.8, 1.35, 12.9, 6.1), (12.0, 13.1), (0, 1.15), (12.0, 12.2, 12.4, 12.6, 12.8, 13.0), x="minutes")
    pair = [(12.40, 0.118 / 2.3548, 1.0, 0, FIRST), (12.65, 0.122 / 2.3548, 0.8, 0, SECOND)]
    hills(c, f, (12.0, 13.1), pair, width=1.6)
    for (m, s, h, _, ink), w, side in zip(pair, (0.118, 0.122), ("left", "right"), strict=True):
        span(c, spot(f, m - w / 2, h / 2), spot(f, m + w / 2, h / 2), ink, 1.3)
        x = m - w / 2 - 0.02 if side == "left" else m + w / 2 + 0.02
        words(c, *spot(f, x, h / 2), f"{w} min", ink, side)
        words(c, spot(f, m, h)[0], spot(f, m, h)[1] + 0.42, f"{m:.2f} min", ink)
    model(c, 13.0, 7.2)
