"""M1, Chapter 14: how long things of plastic are in use."""

from _m1_14 import LIVES, ONE, WRONG, bar, page, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-how-long-in-use", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight bars with years of use in the mean: packaging 0.5, goods of the home 3, other things 5, clothes and threads 5, "
             "electrical things 8, cars and trains 13, machines 20, buildings 35.")
def lives(c):
    page(c, FULL, H)
    rows = sorted(LIVES, key=lambda r: r[1])
    for k, (name, years) in enumerate(rows):
        y = 5.6 - 0.62 * k
        words(c, 3.9, y, name, "ink", "left")
        bar(c, 4.1, y - 0.2, 4.1 + 0.235 * years, y + 0.2, WRONG if k == 0 else ONE)
        words(c, 4.1 + 0.235 * years + 0.15, y, "half a year" if years == 0.5 else f"{years} years", "ink", "right")
    c.segment((4.1, 0.95), (4.1, 5.95), color="ink", width=0.9)
    words(c, 8.5, 0.4, "years in use, in the mean", "mutedtext")
