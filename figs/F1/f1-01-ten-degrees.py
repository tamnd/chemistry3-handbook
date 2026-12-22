"""F1, Chapter 1, fig:uni-ten-degrees. The heat for a cup of 250 g of water: a rise of 10 K, from 20 to 100 °C, and with 283.15 K."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

PER_KELVIN = 250 * 4.18 / 1000                    # kJ/K
BARS = (("by 10 °C", 10, WHOLE), ("from 20 to 100 °C", 80, NUMBER), ("with 283.15 K", 283.15, UNIT))
assert [round(PER_KELVIN * d, 1) for _, d, _ in BARS] == [10.4, 83.6, 295.9]


@figure("f1-01-ten-degrees", size=(FULL, 1.45), kind="graph",
        alt="Three bars for the heat that 250 grams of water take up. Warmer by 10 degrees: 10.5 kilojoules. From 20 to 100 degrees: 84 "
            "kilojoules. Computed with 283.15 kelvin: 296 kilojoules.")
def ten_degrees(c):
    c.fixed = 1.0
    x0, k = 3.5, 7.6 / 300
    for i, (name, d, colour) in enumerate(BARS):
        y, q = 2.2 - 1.0 * i, PER_KELVIN * d
        c.polygon([(x0, y - 0.3), (x0 + k * q, y - 0.3), (x0 + k * q, y + 0.3), (x0, y + 0.3)], fill=tint(colour, 0.6), color=colour, width=0.8)
        c.text((0, y), name, pos="right", gap=0, color=colour)
        c.text((x0 + k * q + 0.2, y), "10.5 kJ" if i == 0 else f"{q:.0f} kJ", pos="right", gap=0, color=colour)
    c.segment((x0, -0.2), (x0, 2.65), color="ink", width=0.9)
