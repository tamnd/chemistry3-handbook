"""P2, Chapter 1, fig:eqp-room-of-air. The air of a small room beside flour of the same mass, both to scale."""

from _p2_01 import CO2, MARK

from chb.figlib import WIDE, figure, tint

ALT = ("A small room, 4 m wide, 3 m deep and 2.5 m high, with a door in the back wall. On its floor stands a stack of 35 "
       "bags of flour of 1 kg each. The words say that the air in the room has a mass of 35 kg.")

# mole fractions of dry air and the molar masses of its three main gases, 25 °C and 1 bar
M_AIR = 0.7808 * 28.014 + 0.2095 * 31.998 + 0.0093 * 39.95
KG = 4 * 3 * 2.5 * 1000 * 1e5 / 8.314 / 298.15 * M_AIR / 1e6
assert abs(KG - 35.0) < 0.3, KG


@figure("p2-01-room-of-air", size=(WIDE, 2.55), alt=ALT, kind="drawing")
def room_of_air(c):
    k = 2.3                                                             # units of the canvas for one metre

    def p(x, y, z):                                                     # to the right, into the room, up
        return k * (x + 0.36 * y), k * (z + 0.3 * y)

    c.path([p(0, 0, 0), p(4, 0, 0), p(4, 3, 0), p(0, 3, 0)], closed=True, color=None, fill=tint("ink", 0.88))
    c.path([p(0, 3, 0), p(4, 3, 0), p(4, 3, 2.5), p(0, 3, 2.5)], closed=True, color=None, fill=tint(CO2, 0.93))
    c.path([p(0, 0, 0), p(0, 3, 0), p(0, 3, 2.5), p(0, 0, 2.5)], closed=True, color=None, fill=tint(CO2, 0.87))
    c.path([p(2.75, 3, 0), p(3.6, 3, 0), p(3.6, 3, 2.0), p(2.75, 3, 2.0)], closed=True, width=0.8, fill=tint(MARK, 0.75))
    c.circle(p(2.87, 3, 1.0), 0.07, fill="ink")
    for a, b in ((p(0, 3, 0), p(4, 3, 0)), (p(0, 3, 0), p(0, 3, 2.5)), (p(0, 0, 0), p(0, 3, 0)), (p(4, 0, 0), p(4, 3, 0)),
                 (p(0, 0, 0), p(4, 0, 0)), (p(0, 0, 0), p(0, 0, 2.5)), (p(0, 0, 2.5), p(0, 3, 2.5)),
                 (p(0, 3, 2.5), p(4, 3, 2.5)), (p(4, 3, 0), p(4, 3, 2.5))):
        c.segment(a, b, width=0.8)
    for row in range(5):                                                # a bag of flour is about 11 cm by 16 cm
        for i in range(7):
            (x0, y0), (x1, y1) = p(0.75 + 0.115 * i, 1.0, 0.165 * row), p(0.75 + 0.115 * i + 0.11, 1.0, 0.165 * row + 0.16)
            c.rounded_rect(x0, y0, x1, y1, 0.04, width=0.5, fill="white")
    c.text(p(1.65, 1.0, 0.42), "35 bags of flour, 1 kg each", pos="right", gap=0.1)
    c.text(p(1.3, 3, 1.75), "the air: 35 kg")
    c.text((p(2, 0, 0)[0], -0.4), "4 m")
    c.text(((p(4, 0, 0)[0] + p(4, 3, 0)[0]) / 2 + 0.25, p(4, 1.5, 0)[1] - 0.12), "3 m", pos="right")
    c.text((p(4, 3, 0)[0] + 0.12, p(4, 3, 1.25)[1]), "2.5 m", pos="right")
