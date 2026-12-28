"""The share of empty sodium places in pure salt on log paper against 1/T, without and with the entropy of the neighbours."""

from _m2_vac import *

TS = (1000, 800, 600, 500, 400, 350, 298)


@figure("m2-09-share-against-temperature", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two straight, parallel lines on log paper. The axis shows the temperature from 1074 to 298 kelvin, spaced as one over the temperature. The lower line, without the entropy of the neighbours, falls from 1 in 100,000 to 1 in a million million million. The upper line, with it, lies 22 times higher.")
def table_e(c):
    page(c, FULL, 3.1)
    at = plot(c, 1.6, 1.25, 11.4, 5.7, (1000 / 1100, 1000 / 290), (-18, -2), [1000 / t for t in TS], list(range(-18, 0, 4)),
              "temperature in K", "share of empty places for sodium", xwords=[str(t) for t in TS], ywords=[tens(k) for k in range(-18, 0, 4)])
    for shake, ink in ((0, BLUE), (SHAKE, AMBER)):
        a, b = 1000 / 1074, 1000 / 298
        c.segment(at(a, math.log10(share(1074, shake))), at(b, math.log10(share(298, shake))), color=ink, width=2.2)
        for t in (298, 500, 800, 1000, 1074):
            c.circle(at(1000 / t, math.log10(share(t, shake))), 0.085, fill=ink, color=ink)
    words(c, *at(1.9, -6.3), "with the entropy of the neighbours", "right", AMBER)
    words(c, *at(1.72, -11.6), "from the cost alone", "left", BLUE)
    c.segment(at(1000 / 1074, -18), at(1000 / 1074, -2), color=GREY, width=1.0, dash="dashed")
    words(c, *at(1000 / 1074, -16.8), "salt melts", "right", GREY, gap=4)
    note(c, 1.6, 0.47, "computed from the pair in salt, model", "right")
