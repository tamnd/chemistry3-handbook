"""M3, Chapter 9, fig:lum-far. The light that is left against the distance, for three glasses."""

import math

from _m3_09 import CERAMIC, CRACK, PULL, curve, page, plot, says, words

from chb.figlib import FULL, figure

H = 2.95


def left(db, km):
    return 10 ** (-db * km / 10)


assert abs(left(0.17, 100) - 0.02) < 5e-4


@figure("m3-09-how-far-it-goes", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that is left, in percent, against the distance from one metre to a thousand kilometres, on a scale of powers of ten. Glass with 1,000 decibels per kilometre is dark after some ten "
            "metres, glass with 20 after about a kilometre, and glass with 0.17 only after some hundred kilometres. A dashed line marks one percent.")
def far(c):
    page(c, FULL, H)

    def show(u):
        return f"{round(10 ** (u + 3)):,} m" if u < 0 else f"{round(10**u):,} km"

    at = plot(c, (1.4, 1.25, 12.6, 6.3), (-3, 3), (0, 100), range(-3, 4), (0, 20, 40, 60, 80, 100), "distance", "light that is left, in percent", grid=True, tick=show)
    for db, word, ink in ((1000, ["1,000 dB/km,", "before 1966"], CRACK), (20, ["20 dB/km,", "the goal"], CERAMIC), (0.17, ["0.17 dB/km,", "today"], PULL)):
        curve(c, at, lambda u, db=db: 100 * left(db, 10**u), -3, 3, colour=ink, width=2.0, n=240)
        x, y = at(math.log10(10 * -math.log10(0.62) / db), 62)
        words(c, x + 0.25, y + 0.55, word, pos="right", gap=0, colour=ink)
    says(c, 13.3, 0.25, "computed", pos="left")
