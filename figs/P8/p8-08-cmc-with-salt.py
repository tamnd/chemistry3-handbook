"""P8, Chapter 8: the measured cmc of sodium dodecyl sulfate with table salt, and the line of the fixed product."""

from _p8_08 import CMC, EDGE, FULL, HEAD, SALT, SEAT, curve, dot, figure, page, plot, says, with_salt, words

assert abs(with_salt(0) - CMC) < 1e-6 and len(SALT) == 9
assert all(abs(with_salt(s) / v - 1) < 0.17 for s, v, _ in SALT)


@figure("p8-08-cmc-with-salt", size=(FULL, 3.3), kind="graph",
        alt="The cmc in millimoles per litre against the added salt from 0 to 400 millimoles per litre. It starts at 8.2 without salt, falls "
            "steeply to about 3.1 at 30 and 1.4 at 100, and then slowly to 0.7 at 400. Nine measured points lie on or close to the line "
            "of the fixed product.")
def salt(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.3, 1.45, 12.8, 7.1), (0, 420), (0, 9), (0, 100, 200, 300, 400), (0, 2, 4, 6, 8), "table salt, mmol/L", "cmc, mmol/L", grid=True)
    curve(c, at, with_salt, 0, 420, SEAT, 1.5, n=300)
    dot(c, at(0, CMC), r=3)
    for s, v, how in SALT:
        dot(c, at(s, v), "measured" if how == "current" else "invented", r=3 if how == "current" else 3.6)
    words(c, at(12, 0)[0], at(0, 8.25)[1], "8.2 without salt", pos="right", colour=EDGE)
    x, y = at(106, 1.9)
    words(c, x, y + 0.45, ["with 100 mmol/L", "a sixth of it is enough"], pos="right", colour=HEAD)
    x, y = at(235, 6.6)
    dot(c, (x, y), r=3)
    words(c, x + 0.2, y, "by the current", pos="right")
    dot(c, (x, y - 0.5), "invented", r=3.6)
    words(c, x + 0.2, y - 0.5, "by a dye", pos="right")
    c.segment((x - 0.2, y - 1.0), (x + 0.2, y - 1.0), color=SEAT, width=1.5)
    words(c, x + 0.2, y - 1.0, "line of the fixed product", pos="right")
    says(c, 12.9, 0.3, "measured, at 25 °C")
