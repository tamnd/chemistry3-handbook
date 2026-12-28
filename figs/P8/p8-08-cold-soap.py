"""P8, Chapter 8: the cmc against temperature, and the line for how much soap dissolves. They cross at the Krafft point."""

import math

from _p8_08 import BACK, EDGE, FULL, HEAD, HEAT, OILEDGE, SEAT, curve, dot, figure, page, plot, poly, says, soap, tint, words

CROSS = 10
PTS = [(t, v) for t, v in HEAT.items() if t <= 50]


def dissolves(t):
    """An idea, not a measurement: it grows by a factor e for each 9 degrees and meets the cmc at 10 degrees."""
    return HEAT[CROSS] * math.exp((t - CROSS) / 9)


@figure("p8-08-cold-soap", size=(FULL, 3.4), kind="graph",
        alt="Soap in the water against temperature from 0 to 50 degrees. The cmc is nearly level, between 8.2 and 9.2 millimoles per litre, "
            "with measured points from 10 degrees on. A dashed line for how much dissolves rises steeply and crosses it at about 10 degrees. "
            "Left of the dashed line there are crystals, below both lines only single molecules, and above the cmc to the right there are balls.")
def cold(c):
    page(c, FULL, 3.4)
    box = (1.3, 1.45, 12.8, 7.3)
    at = plot(c, box, (0, 52), (0, 25), (0, 10, 20, 30, 40, 50), (0, 5, 10, 15, 20, 25), "temperature, °C", "soap in the water, mmol/L")
    top = CROSS + 9 * math.log(25 / HEAT[CROSS])
    line = [(t / 10, dissolves(t / 10)) for t in range(0, 101)]
    up = [(CROSS + (top - CROSS) * k / 40, dissolves(CROSS + (top - CROSS) * k / 40)) for k in range(41)]
    c.path([at(*p) for p in [(0, 25), *line, *up]], closed=True, color=None, fill=tint(EDGE, 0.9), layer=BACK)
    c.path([at(*p) for p in [*up, (52, 25), (52, 9.3), *reversed(PTS)]], closed=True, color=None, fill=tint(OILEDGE, 0.85), layer=BACK)
    curve(c, at, dissolves, 0, top, SEAT, 1.8, "dashed")
    poly(c, at, PTS, EDGE, 1.4)
    for p in PTS:
        dot(c, at(*p), r=2.8)
    p = at(CROSS, HEAT[CROSS])
    c.circle(p, 0.22, color=HEAD, width=1.6)
    words(c, p[0] + 0.05, at(0, 5.7)[1], "Krafft point", pos="right", colour=HEAD)
    words(c, at(0.6, 0)[0], at(0, 18.5)[1], ["crystals, and", "a few single", "molecules"], pos="right", colour=EDGE)
    words(c, at(34, 0)[0], at(0, 18)[1], ["balls and", "single molecules"], colour=OILEDGE)
    words(c, at(34, 0)[0], at(0, 3)[1], "only single molecules")
    words(c, at(41, 0)[0], at(0, 10.4)[1], "cmc", colour=EDGE)
    words(c, at(20.3, 0)[0], at(0, 23)[1], "how much dissolves", pos="right", colour=SEAT)
    for x, y, a in ((21, 2.3, 40), (47, 5.6, 160)):
        soap(c, at(x, y), a, -1, 0.5, 0.09, swing=0.03, width=0.9)
    says(c, 12.9, 0.3, "measured points, drawn dashed line")
