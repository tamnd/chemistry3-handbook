"""P1, Chapter 2, fig:mol-map-builder. The map with numbers for 5.00 g of carbon dioxide; the moving twin is mole-map-builder."""

from _p1_02 import GAS_MASS, MARK, NA, VM

from chb.figlib import FULL, figure, tint

MASS, M = 5.00, GAS_MASS["CO2"]
AMOUNT = MASS / M
assert (round(AMOUNT, 4), round(AMOUNT * NA / 1e22, 2), round(AMOUNT * VM, 2)) == (0.1136, 6.84, 2.82)
HALF_W, HALF_H = 1.45, 0.62


def town(c, x, y, name, value, fill="white"):
    c.rounded_rect(x - HALF_W, y - HALF_H, x + HALF_W, y + HALF_H, 0.18, fill=fill, width=1.0)
    c.text((x, y + 0.27), name)
    c.label((x, y - 0.27), value, pos="center")


@figure("p1-02-mole-map-builder", size=(FULL, 2.2), kind="map",
        alt="The map of four towns with numbers for carbon dioxide. Mass 5.00 g on the left, amount 0.1136 mol in the "
            "middle, 6.84 times ten to the 22 molecules on the right, gas volume 2.82 L below. From mass to amount: "
            "divide by 44.009. From amount to molecules: multiply by 6.022 times ten to the 23. From amount to volume: "
            "multiply by 24.79. The way back turns each of them around.")
def mole_map_builder(c):
    town(c, -5.2, 0, "mass", "5.00\\;\\mathrm{g}")
    town(c, 0, 0, "amount", "0.1136\\;\\mathrm{mol}", fill=tint(MARK, 0.85))
    town(c, 5.2, 0, "molecules", "6.84\\times10^{22}")
    town(c, 0, -2.6, "gas volume", "2.82\\;\\mathrm{L}")
    a, b = 5.2 - HALF_W - 0.1, HALF_W + 0.1
    for side, over, under in ((-1, "\\div\\, 44.009", "\\times\\, 44.009"),
                              (1, "\\times\\, 6.022\\!\\cdot\\!10^{23}", "\\div\\, 6.022\\!\\cdot\\!10^{23}")):
        left, right = sorted((side * a, side * b))
        c.arrow((left, 0.2), (right, 0.2), color=MARK, width=1.3)
        c.arrow((right, -0.2), (left, -0.2), color=MARK, width=1.3)
        c.label(((left + right) / 2, 0.62), over, pos="center")
        c.label(((left + right) / 2, -0.62), under, pos="center")
    top, low = -HALF_H - 0.1, -2.6 + HALF_H + 0.1
    c.arrow((-0.2, top), (-0.2, low), color=MARK, width=1.3)
    c.arrow((0.2, low), (0.2, top), color=MARK, width=1.3)
    c.label((-0.5, -1.3), "\\times\\, 24.79", pos="left", gap=0)
    c.label((0.5, -1.3), "\\div\\, 24.79", pos="right", gap=0)
