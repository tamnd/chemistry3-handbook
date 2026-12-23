"""O1, Chapter 10, fig:alk-two-hills. Two ways out of one valley: the ends from heats of formation, the hills drawn."""

import math

from _o1_10 import GREY, HIGH, LOW, POOR, mid, page, words
from _o1_numbers import FORMATION

from chb.figlib import FULL, figure

H, X, ZERO, UNIT = 3.5, 6.73, 3.95, 0.0365
F = FORMATION
START = F["propene"] + F["hydrogen bromide"]
TO2, TO1 = F["2-bromopropane"] - START, F["1-bromopropane"] - START
assert round(START, 1) == -15.9 and round(TO2, 1) == -82.6 and round(TO1, 1) == -76.1
# the hills and the valleys of the cations are drawn
WAYS = [(1, LOW, [0, 78, 58, 68, TO2]), (-1, HIGH, [0, 108, 92, 101, TO1])]
XS = [0.45, 1.75, 2.75, 3.6, 5.0]


@figure("o1-10-two-hills-from-propene", size=(FULL, H), kind="energy-profile",
        alt="A valley in the middle: propene and hydrogen bromide. To the right a lower first hill, a valley with the secondary cation, a small second hill and "
            "the end 2-bromopropane, 82.6 kilojoules per mole below the start. To the left a higher first hill, a higher valley with the primary "
            "cation, and the end 1-bromopropane, 76.1 below the start.")
def hills(c):
    page(c, FULL, H)
    c.segment((X - XS[0], ZERO), (X + XS[0], ZERO), width=1.2)
    c.segment((X - 6.4, ZERO), (X + 6.4, ZERO), color="muted", width=0.4, dash="dashed")
    mid(c, "propene", X, ZERO - 0.45, bond=0.55)
    words(c, X, ZERO - 1.0, "+ HBr")
    for s, colour, e in WAYS:
        pts = []
        for i in range(4):
            for k in range(41):
                u = k / 40
                pts.append((X + s * (XS[i] + u * (XS[i + 1] - XS[i])), ZERO + UNIT * (e[i] + (e[i + 1] - e[i]) * (1 - math.cos(math.pi * u)) / 2)))
        pts.append((X + s * 6.2, ZERO + UNIT * e[-1]))
        c.curve(pts, color=colour)
        cation = r"$\mathrm{CH_3{-}\overset{+}{C}H{-}CH_3}$" if s > 0 else r"$\mathrm{CH_3{-}CH_2{-}\overset{+}{C}H_2}$"
        x, y = X + s * XS[2], ZERO + UNIT * e[2]
        words(c, x + s * 0.1, y - 0.5, cation, POOR)
        words(c, x + s * 0.1, y - 1.0, "secondary" if s > 0 else "primary", GREY)
        x, y = X + s * 5.65, ZERO + UNIT * e[-1]
        mid(c, "2-bromopropane" if s > 0 else "1-bromopropane", x, y + 0.65, bond=0.5)
        words(c, x, y - 0.35, f"$-{-e[-1]:.1f}$", colour)
        words(c, X + s * XS[1], ZERO + UNIT * e[1] + 0.3, "first hill", colour)
    words(c, X, 0.65, "ends: measured heats, kJ/mol", GREY)
    words(c, X, 0.22, "hills and cations: drawn, not measured", GREY)
