"""T2, Chapter 9, fig:dst-heat-in-heat-out. The heat goes in below and comes out above as a band of the same width."""

from _t2_09 import FULL, GREY, HEAT, OUR, TEMPERATURES, page, rect, shade, shell, tint, words
from _t2_08 import boils

from chb.figlib import MAIN, figure

KJ = 32 * 0.5 * (OUR.r + 1)
TOP, LOW = boils(0.95)[0], TEMPERATURES[-1]
assert round(KJ) == 42 and round(LOW) == 109 and 81 <= round(TOP) <= 82


@figure("t2-09-heat-in-heat-out", size=(FULL, 3.4), kind="drawing",
        alt="A tower with twelve floors. A broad red band of 42 kilojoules enters at the boiler at the bottom from the left, climbs through the "
            "tower and leaves with the same width at the condenser at the top to the right. Beside it a scale of temperature runs from "
            "109 degrees below to 82 degrees above.")
def views(c):
    page(c, FULL, 3.4)
    x, y, w, h = 5.4, 1.2, 2.2, 6.0
    shell(c, x, y, w, h, fill="#FFFFFF")
    for i, (share, _) in enumerate(OUR.floors[:11]):
        v = y + h - 0.35 - 0.46 * i
        rect(c, x + 0.05, v, x + w - 0.05, v + 0.13, colour=None, fill=shade(share), k=0.0, width=0)
    b = 0.55                                                        # half the width of the band
    m, lo, hi = x + w / 2, 1.35, 7.0
    band = [(1.6, lo - b), (m + b, lo - b), (m + b, hi - b), (10.6, hi - b), (10.6, hi - b - 0.3), (11.5, hi), (10.6, hi + b + 0.3), (10.6, hi + b),
            (m - b, hi + b), (m - b, lo + b), (1.6, lo + b)]
    c.path(band, closed=True, color=HEAT, width=1.2, fill=tint(HEAT, 0.72), layer=MAIN, opacity=0.8)
    words(c, 3.3, lo, "42 kJ in")
    words(c, 9.1, hi, "42 kJ out")
    words(c, 3.3, lo + 0.95, "boiler, 109 °C", colour=HEAT)
    words(c, 9.1, hi - 1.0, "condenser, 82 °C", colour=HEAT)
    c.arrow((9.0, 1.6), (9.0, 5.3), color=GREY, width=1.2)
    words(c, 9.25, 3.6, ["The same heat, but colder.", "This fall is what you pay."], pos="right")
    words(c, 9.0, 1.2, "109 °C", colour=GREY)
    words(c, 1.0, 6.3, ["for one mole of feed,", f"$R = {OUR.r:g}$"], pos="right", colour="mutedtext")
