"""P10, Chapter 7, section 2. From the share to the radiocarbon age, with the same band at three places."""

import math

from _p10_07 import CARBON, MEAN, curve, page, plot, says, words

from chb.figlib import BACK, FULL, figure, tint

H = 3.4
BAND = 0.003


def age(share):
    return -MEAN * math.log(share)


def doubt(share):
    return MEAN * BAND / share


assert [round(doubt(f)) for f in (0.9, 0.5, 0.1)] == [27, 48, 241]


@figure("p10-07-share-to-age", size=(FULL, H), kind="graph",
        alt="The radiocarbon age against the share. The curve begins at zero for the share 1, passes 5,568 at one half and climbs ever more steeply to 24,000 at 0.05. A band of the same width in the share gives plus or minus 27 years at 0.90, 48 years at 0.50 and 241 years at 0.10.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.15, 12.9, 7.6), (1, 0), (0, 25), (1.0, 0.8, 0.6, 0.4, 0.2, 0), (0, 5, 10, 15, 20, 25), "share $F$", "radiocarbon age BP, in thousands", grid=True, tick=lambda v: f"{v:.1f}")
    curve(c, at, lambda f: age(f) / 1000, 1, 0.05, colour=CARBON, width=2.0)
    for f, dx, dy in ((0.9, 0.15, 2.45), (0.5, -0.2, 4.0), (0.1, -2.6, 1.6)):
        v = age(f) / 1000
        (x, y), w = at(f, v), 0.05
        c.path([(x - w, at(f, 0)[1]), (x + w, at(f, 0)[1]), (x + w, y), (x - w, y)], closed=True, color=None, width=0, fill=tint("#1D4ED8", 0.55), layer=BACK)
        c.path([(1.7, y - 0.03), (x, y - 0.03), (x, y + 0.03), (1.7, y + 0.03)], closed=True, color=None, width=0, fill=tint("#1D4ED8", 0.55), layer=BACK)
        words(c, x + dx, at(f, v + dy)[1], [f"{round(age(f), -1):,.0f} BP", rf"$\pm$ {doubt(f):.0f} years"], colour="#1D4ED8", halo=True)
    says(c, 13.35, 0.2, "model")
