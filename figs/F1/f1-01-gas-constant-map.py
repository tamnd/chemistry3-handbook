"""F1, Chapter 1, fig:uni-gas-constant-map. Four values of the gas constant and the factors between them."""

from _f1_01 import CAL, NUMBER, TORR, UNIT, R

from chb.figlib import FULL, figure

VALUES = {"J": R, "bar": R / 100, "Torr": 1000 * R / TORR, "cal": R / CAL}
assert [round(v, k) for v, k in zip(VALUES.values(), (3, 5, 2, 3), strict=True)] == [8.314, 0.08314, 62.36, 1.987]


def card(c, x, y, number, unit, w=3.2):
    c.polygon([(x - w / 2, y - 0.75), (x + w / 2, y - 0.75), (x + w / 2, y + 0.75), (x - w / 2, y + 0.75)], fill="#F6F4EE", color="muted", width=0.8)
    c.text((x, y + 0.33), number, pos="center", color=NUMBER)
    c.text((x, y - 0.35), unit, pos="center", color=UNIT)


def factor(c, x, y, top, low, w=1.0):
    c.text((x, y + 0.3), top, pos="center")
    c.segment((x - w, y), (x + w, y), color="ink", width=0.8)
    c.text((x, y - 0.32), low, pos="center")


@figure("f1-01-gas-constant-map", size=(FULL, 2.6), kind="map",
        alt="Four cards. 8.314 joules per mole and kelvin at the lower left. An arrow with the factor 1 litre bar over 100 joules goes right to "
            "0.08314 litre bar per mole and kelvin. From there an arrow with 750.06 torr over 1 bar goes up to 62.36 litre torr per mole "
            "and kelvin. An arrow with 1 calorie over 4.184 joules goes from the first card to 1.987 calories per mole and kelvin.")
def gas_constant_map(c):
    assert round(1e5 / TORR, 2) == 750.06
    c.fixed = 1.0
    card(c, 1.6, 1.0, "8.314", "J/(mol K)")
    card(c, 9.0, 1.0, "0.08314", "L bar/(mol K)")
    card(c, 9.0, 4.9, "62.36", "L Torr/(mol K)")
    card(c, 1.6, 4.9, "1.987", "cal/(mol K)")
    c.arrow((3.35, 1.0), (7.25, 1.0), color="ink", width=1.4)
    factor(c, 5.3, 1.75, "1 L bar", "100 J")
    c.arrow((9.0, 1.85), (9.0, 4.05), color="ink", width=1.4)
    factor(c, 10.6, 2.95, "750.06 Torr", "1 bar", 1.25)
    c.arrow((1.6, 1.85), (1.6, 4.05), color="ink", width=1.4)
    factor(c, 2.9, 2.95, "1 cal", "4.184 J")
