"""B1, Chapter 7, fig:enz-fits-top. A box for the straight stick and a box for the bent stick, each with its energy profile. Drawn, not measured."""

from _b1 import PROTEIN, RIGHT, STRUT, WRONG, page, tint
from _b1_07 import GREY, frame, way
from chb.figlib import FULL, figure

WATER = [(0, 0), (2.7, 60), (5.2, -12)]                    # way in cm, energy as drawn
CASES = [("holds S best", WRONG, [(0, 0), (1.1, -32), (2.7, 60), (5.2, -12)]),
         ("holds the top best", RIGHT, [(0, 0), (1.1, -6), (2.7, 22), (5.2, -12)])]


@figure("b1-07-fits-the-top", size=(FULL, 3.4), kind="graph",
        alt="Two pockets. The left one has a flat floor, and a straight stick fits it without a gap. Below it the profile goes down into a deep valley "
            "and then over a top as high as in water, so the climb is longer than that of the grey curve. The right pocket has a bent floor, and a bent "
            "stick fits it. Its profile has a shallow valley and a much lower top.")
def draw(c):
    page(c, FULL, 3.4)
    for k, (words, colour, stations) in enumerate(CASES):
        x = 0.3 + 6.7 * k
        # the pocket
        m, floor = x + 3.1, 7.0
        inside = [(m + 1.0, floor), (m - 1.0, floor)] if k == 0 else [(m + 1.0, floor + 0.2), (m, floor - 0.35), (m - 1.0, floor + 0.2)]
        c.polygon([(m - 1.7, 6.35), (m + 1.7, 6.35), (m + 1.7, 7.75), (m + 1.0, 7.75), *inside, (m - 1.0, 7.75), (m - 1.7, 7.75)],
                  fill=tint(PROTEIN, 0.7), color=PROTEIN, width=0.9)
        dx, up = 0.88, 0.17
        stick = [(m - dx, floor + up), (m + dx, floor + up)] if k == 0 else [(m - dx, floor + 0.32), (m, floor - 0.17), (m + dx, floor + 0.32)]
        c.path(stick, color="#374151", width=4.2)
        c.text((m, 8.2), STRUT + words, color=colour)
        # the profile
        def at(a, e, x=x):
            return x + 0.45 + a, 2.75 + 0.045 * e
        frame(c, x, 0.8, 6.1, 4.9)
        c.path(way(WATER, at), color=GREY, width=1.8)
        c.path(way(stations, at), color=colour, width=2.3)
        low, top = stations[1][1], stations[2][1]
        q = at(1.1, low)
        c.segment(q, at(3.0, low), color="muted", width=0.7, dash="dotted")
        c.arrow(at(2.7, low), at(2.7, top - 2), color=colour, width=1.2, both=True)
        c.text(at(2.7, (low + top) / 2 if k == 0 else low - 1), STRUT + ("longer" if k == 0 else "shorter"), pos="right" if k == 0 else "below",
               color=colour, gap=3)
    c.text((0.3 + 6.7 + 0.45 + 3.6, 5.05), STRUT + "in water", pos="right", color=GREY, gap=0)
