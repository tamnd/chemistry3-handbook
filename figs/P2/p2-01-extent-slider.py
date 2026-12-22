"""P2, Chapter 1, fig:eqp-extent-slider. The five amounts as bars at three extents, for 5.00 g of each powder.

The moving figure interactive/extent-slider has the same bars.
"""

from _p2_01 import ACID, CO2, LEFT, RIGHT, SALT, SODA, WATER, molar

from chb.figlib import FULL, figure, tint

START = {"NaHCO3": 5000 / molar("NaHCO3"), "C6H8O7": 5000 / molar("C6H8O7")}  # mmol
END = START["NaHCO3"] / 3
NU = {**{s: -n for s, n in LEFT.items()}, **RIGHT}
BARS = [("NaHCO3", SODA, "soda"), ("C6H8O7", ACID, "acid"), ("CO2", CO2, "CO₂"), ("H2O", WATER, "water"),
        ("Na3C6H5O7", SALT, "citrate")]
STATES = (0.0, 10.0, END)


def amounts(xi):
    return [START.get(s, 0) + NU[s] * xi for s, _, _ in BARS]


TABLE = [[round(n, 1) + 0 for n in amounts(x)] for x in STATES]
assert TABLE == [[59.5, 26.0, 0, 0, 0], [29.5, 16.0, 30.0, 30.0, 10.0], [0, 6.2, 59.5, 59.5, 19.8]], TABLE
ALT = ("Three bar charts of the amounts in mmol. At the extent 0: soda 59.5, acid 26.0, no products. At 10.0 mmol: soda "
       "29.5, acid 16.0, carbon dioxide 30.0, water 30.0, citrate 10.0. At 19.8 mmol: soda 0, acid 6.2, carbon "
       "dioxide 59.5, water 59.5, citrate 19.8.")


@figure("p2-01-extent-slider", size=(FULL, 2.6), alt=ALT, kind="graph")
def extent_slider(c):
    k, step, wide = 0.068, 0.95, 5.55
    for i, xi in enumerate(STATES):
        x0 = i * wide
        c.segment((x0 - 0.05, 0), (x0 + 5 * step - 0.05, 0), width=0.9)
        for j, ((_, colour, name), n) in enumerate(zip(BARS, amounts(xi))):
            x = x0 + step * (j + 0.45)
            if n > 0.01:
                c.path([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, k * n), (x - 0.3, k * n)], closed=True, color=colour,
                       width=0.8, fill=tint(colour, 0.45))
            c.text((x, k * max(n, 0) + 0.25), f"{abs(n):.1f}" if n > 0.01 else "0", color=colour)
            c.text((x, -0.32 - 0.42 * (j % 2)), name)
        c.label((x0 + 2.35, 5.05), f"\\xi = {xi:.1f}\\ \\mathrm{{mmol}}" if i else "\\xi = 0", pos="center")
