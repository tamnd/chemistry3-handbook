"""F3, Chapter 4, fig:tru-air-holds-up. One kilogram of water and one of steel, and the air that each pushes away."""

from _f3_04 import LATER, MEAN, READ

from chb.figlib import WIDE, figure, tint

AIR, WATER, STEEL = 1.2, 998.2, 8000.0      # kg/m3
CASES = (("1 kg of water", WATER, 0.0, READ, "1.00 L", "1.2 g of air"), ("1 kg of steel", STEEL, 5.6, LATER, "0.125 L", "0.15 g of air"))
assert abs(1000 / WATER - 1.00) < 0.005 and abs(1000 / STEEL - 0.125) < 1e-9
assert abs(AIR * 1000 / WATER - 1.2) < 0.005 and abs(AIR * 1000 / STEEL - 0.15) < 1e-9
EDGE = 2.6                                  # the edge of a cube of 1 litre


@figure("f3-04-air-holds-up", size=(WIDE, 2.2), kind="drawing",
        alt="A large cube of water, 1 litre, and a small cube of steel, an eighth of a litre. An arrow points up from each: 1.2 "
            "grams of air for the water and 0.15 grams of air for the steel.")
def air_holds_up(c):
    c.segment((-1.2, 0), (9.6, 0), width=1.0)
    for name, density, x, colour, volume, push in CASES:
        a = EDGE * (1000 / density) ** (1 / 3)
        d = 0.32 * a
        front = [(x, 0), (x + a, 0), (x + a, a), (x, a)]
        c.path([(x, a), (x + d, a + d), (x + a + d, a + d), (x + a, a)], closed=True, color=colour, fill=tint(colour, 0.86), width=0.8)
        c.path([(x + a, 0), (x + a + d, d), (x + a + d, a + d), (x + a, a)], closed=True, color=colour, fill=tint(colour, 0.6), width=0.8)
        c.path(front, closed=True, color=colour, fill=tint(colour, 0.75), width=0.8)
        c.text((x + a / 2, a / 2), volume, pos="center")
        middle, top = x + (a + d) / 2, a + d
        c.arrow((middle, top + 0.15), (middle, top + 1.15), color=MEAN, width=1.5)
        c.text((middle + 0.2, top + 0.75), push, pos="right", gap=0, color=MEAN)
        c.text((x + a / 2, -0.4), name, pos="center", color=colour)
