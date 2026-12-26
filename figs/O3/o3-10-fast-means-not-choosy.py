"""O3, Chapter 10, fig:may-choosy. How many times faster one partner is than the other, for calm and hot cations."""

from _o3_10 import CEILING, GREY, IN, at, dots, math, page, partner, plot, spot, words

from chb.figlib import FULL, figure

H = 2.9
A, B = partner("4-methylphenoxide"), partner("chloride")


def k(pair, e):
    return 1 / (10 ** -at(pair, e) + 1 / CEILING)


def times(e):
    return k(A, e) / k(B, e)


@figure("o3-10-fast-means-not-choosy", size=(FULL, H), kind="graph",
        alt="A curve that starts near 190 for the calmest cation, falls slowly to 64 at E = 0, and then falls fast: 22 at 3.63, 4.0 at 5.47 and nearly 1 at 8.")
def choosy(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.25, 12.4, 6.2), (-10, 10), (0, 2.5), range(-10, 11, 2), (0, 1, 2), y="4-methylphenoxide against chloride: how many times as fast", ylabels=("1", "10", "100"))
    f.curve(lambda e: math.log10(times(e)), -10, 10, color=IN, width=1.6)
    for e in (-9.45, 0, 3.63, 5.47):
        dots(c, f, [(e, math.log10(times(e)))], IN, 0.1)
        p = spot(f, e, math.log10(times(e)))
        v = times(e)
        words(c, p[0] + 0.1, p[1] + 0.35, f"{float(f'{v:.2g}'):.1f}" if v < 10 else f"{float(f'{v:.2g}'):.0f}", IN, "right")
    words(c, 12.3, 2.4, "1: no choice", GREY, "left")
    words(c, 3.2, 3.6, "nearly parallel lines", GREY)
    words(c, 10.7, 4.6, "at the ceiling", GREY)
