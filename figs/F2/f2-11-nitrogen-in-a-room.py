"""F2, Chapter 11, fig:air-room. The share of oxygen after x litres of liquid nitrogen have become a gas in a closed room, in the careful way.

The gas pushes fresh air out first: share = 20.9 (1 - 0.692 x / V). 692 L of gas per litre: 806.1 g/L (NIST), 28.0134 g/mol, 20 degrees C, 101 325 Pa.
"""

import math

from _f2_11 import GOOD, HOT, NITROGEN

from chb.figlib import FULL, figure

GAS = 806.1 / 28.0134 * 8.314462618 * 293.15 / 101325       # m3 of gas from one litre of the liquid
assert math.isclose(GAS, 0.692, abs_tol=0.0005)
BAD = "#C0392B"
ROOMS = [(4, BAD), (20, HOT), (40, GOOD), (100, NITROGEN)]


def share(x, room):
    return 20.9 * (1 - GAS * x / room)


assert round(share(10, 20), 1) == 13.7
assert round(share(5, 40), 1) == 19.1


def at(x, y):
    return 1.35 + 0.4 * x, 0.95 + 0.215 * y


@figure("f2-11-nitrogen-in-a-room", size=(FULL, 2.6), kind="graph",
        alt="A graph with the litres of liquid nitrogen from 0 to 20 across and the percent of oxygen in the air upwards. Four straight lines start at 20.9 percent. In a room of 100 cubic metres the line ends at 18.0 percent, "
            "in 40 cubic metres at 13.7, and in 20 cubic metres at 6.4. In 4 cubic metres, the size of a lift, it falls to zero before 6 litres. A dashed line at 19.5 percent is the limit at work in the United States. Three bands are marked: from 19.5 to 14 percent a person is less alert, under 14 percent a person tires quickly and judges badly, under 10 percent a person faints.")
def room(c):
    c.view(0, 13.4, 0, 6.57)
    x1 = 20
    c.polygon([at(0, 0), at(x1, 0), at(x1, 10), at(0, 10)], fill="#F3D3CF", color=None)
    c.polygon([at(0, 10), at(x1, 10), at(x1, 14), at(0, 14)], fill="#FBEFD9", color=None)
    c.polygon([at(0, 14), at(x1, 14), at(x1, 19.5), at(0, 19.5)], fill="#FDF8EC", color=None)
    c.segment(at(0, 19.5), at(x1, 19.5), color="mutedtext", width=0.8, dash="dashed")
    for y in (0, 5, 10, 14, 20.9):
        c.segment((at(0, y)[0] - 0.12, at(0, y)[1]), at(0, y), width=0.8)
        c.text((at(0, y)[0] - 0.2, at(0, y)[1]), f"{y:g}", pos="left", gap=0)
    for x in range(0, 21, 5):
        c.segment(at(x, 0), (at(x, 0)[0], at(x, 0)[1] - 0.12), width=0.8)
        c.text((at(x, 0)[0], at(x, 0)[1] - 0.36), str(x), gap=0)
    c.segment(at(0, 0), at(21, 0), width=1.0, arrow="->")
    c.segment(at(0, 0), at(0, 24), width=1.0, arrow="->")
    c.text((at(10, 0)[0], 0.2), "litres of liquid nitrogen", gap=0)
    c.text((at(0, 0)[0] + 0.2, at(0, 24)[1]), r"\% oxygen in the air", pos="right", gap=0)
    for v, colour in ROOMS:
        stop = min(x1, v / GAS)
        c.segment(at(0, 20.9), at(stop, max(0.0, share(stop, v))), color=colour, width=1.7)
    for v, colour in ROOMS[1:]:
        c.text((at(x1, 0)[0] + 0.15, at(0, share(x1, v))[1]), rf"\strut {v}\,m$^3$", pos="right", gap=0, color=colour)
    c.text((at(4.6, 0)[0] + 0.1, at(0, 5)[1]), r"\strut 4\,m$^3$, a lift", pos="right", gap=0, color=BAD)
    c.text((at(x1, 0)[0] - 0.12, at(0, 1.6)[1]), r"\strut people faint and die", pos="left", gap=0)
    c.circle(at(10, share(10, 20)), 0.12, fill=HOT, color="white", width=0.8)
    c.text((at(10, 0)[0] + 0.22, at(0, 14.75)[1]), "the example", pos="right", gap=0, color=HOT)
    c.text((at(3.4, 0)[0], at(0, 11.7)[1]), r"\strut tired, poor judgement", pos="right", gap=0)
    c.text((at(1.95, 0)[0], at(0, 15.5)[1]), r"\strut less alert", pos="right", gap=0)
    c.text((at(x1, 0)[0] - 0.12, at(0, 22.3)[1]), r"\strut dashed: 19.5\,\%, the limit at work in the United States", pos="left", gap=0, color="mutedtext")
