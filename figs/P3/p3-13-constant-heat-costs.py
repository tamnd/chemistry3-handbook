"""P3, Chapter 13, fig:sqz-constant-heat-costs. The constant at 450 °C computed on two ways."""

from _p3_13 import GOLD, HOT, K, LEAF, K_flat, page, rect, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
A, B = 1e5 * K(HOT), 1e5 * K_flat(HOT)
assert round(A, 1) == 4.9 and round(B, 1) == 19.2 and round(B / A, 1) == 3.9


@figure("p3-13-constant-heat-costs", size=(FULL, 1.9), kind="graph",
        alt="Two bars for K at 450 degrees Celsius. With the heat of each temperature it is 4.9 in units of ten to the minus "
            "five, with the heat of 25 degrees for the whole road it is 19.2, which is 3.9 times as large.")
def constant_heat_costs(c):
    page(c, FULL, 1.9)
    k = 0.4
    for y, v, t, colour in ((2.75, A, "heat of each temperature", LEAF), (1.35, B, "heat of 25 °C all the way", GOLD)):
        rect(c, 4.7, y, 4.7 + k * v, y + 0.85, tint(colour, 0.55), colour)
        words(c, (4.6, y + 0.42), t, pos="left", gap=2)
        c.text((4.7 + k * v, y + 0.42), f"${v:.1f}\\times10^{{-5}}$", pos="right", gap=5)
    c.segment((4.7, 1.1), (4.7, 3.85), width=1.0)
    c.segment((4.7 + k * A, 1.1), (4.7 + k * A, 2.75), color="muted", width=0.8, dash="dashed")
    c.arrow((4.7 + k * A, 0.8), (4.7 + k * B, 0.8), color=GOLD, width=1.0)
    words(c, (4.7 + k * (A + B) / 2, 0.72), "3.9 times as large", pos="below", color=GOLD, gap=1)
    c.text((4.7, 3.95), "$K$ at 450 °C", pos="above right", gap=2)
