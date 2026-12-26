"""M1, Chapter 14: the plastic of the world from 1950 to 2015 as streams."""

from _m1_14 import GREY, LOOSE, RIGHT, THREE, WRONG, bar, page, stream, words

from chb.figlib import FULL, figure

S = 0.62 / 1000


def band(c, x0, x1, low0, low1, mass, ink, k=0.6):
    stream(c, x0, x1, low0, low1, mass * S, ink, k)

H = 3.0


@figure("m1-14-world-flow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Streams from left to right, with widths that go with the mass in million tonnes. Made: 8300. It parts into 2500 in use and "
             "5800 that became waste. With 500 that went round again, 6300 went through the bins, and these part into 800 burnt, 600 "
             "recycled and 4900 thrown away.")
def flow(c):
    page(c, FULL, H)
    bar(c, 0.9, 1.2, 1.25, 1.2 + 8300 * S, GREY, 0.3)
    words(c, 0.2, 6.75, "made: 8300", "ink", "right")
    band(c, 1.25, 5.0, 1.2 + 5800 * S, 5.2, 2500, THREE)
    band(c, 1.25, 5.0, 1.2, 1.2, 5800, LOOSE)
    words(c, 5.2, 5.2 + 1250 * S, "2500 in use", THREE, "right")
    bar(c, 5.0, 1.2, 5.35, 1.2 + 6300 * S, GREY, 0.3)
    words(c, 3.0, 1.2 + 2900 * S, "waste: 5800")
    words(c, 5.35, 0.65, "6300 through the bins")
    band(c, 5.35, 9.3, 1.2 + 5500 * S, 5.65, 800, WRONG)
    band(c, 5.35, 9.3, 1.2 + 4900 * S, 4.55, 600, RIGHT)
    band(c, 5.35, 9.3, 1.2, 1.0, 4900, GREY)
    words(c, 9.5, 5.65 + 400 * S, "800 burnt", WRONG, "right")
    words(c, 9.5, 4.55 + 300 * S, "600 recycled at least once", RIGHT, "right")
    words(c, 9.5, 1.0 + 2450 * S, "4900 thrown away", "ink", "right")
    words(c, 13.2, 6.75, "million tonnes, 1950 to 2015", "mutedtext", "left")
