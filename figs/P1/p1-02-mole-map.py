"""P1, Chapter 2, fig:mol-map. The map: the amount in moles stands between the mass, the particles and the gas volume."""

from _p1_02 import MARK

from chb.figlib import FULL, figure, tint

HALF_W, HALF_H = 1.45, 0.62


def town(c, x, y, name, symbol, unit, fill="white", dash="solid"):
    c.rounded_rect(x - HALF_W, y - HALF_H, x + HALF_W, y + HALF_H, 0.18, fill=fill, width=1.0, dash=dash)
    c.text((x, y + 0.27), name)
    c.label((x, y - 0.27), f"{symbol}\\;\\text{{in}}\\;\\mathrm{{{unit}}}" if unit else symbol, pos="center")


@figure("p1-02-mole-map", size=(FULL, 2.2), kind="map",
        alt="A map of four towns. The amount n in moles is in the middle. To the left the mass m in grams: divide by the "
            "molar mass M to come from it, multiply by M to go back. To the right the number of particles N: multiply "
            "by the Avogadro constant to go there, divide to come back. Below, with a dashed road, the volume of a gas.")
def mole_map(c):
    town(c, -5.2, 0, "mass", "m", "g")
    town(c, 0, 0, "amount", "n", "mol", fill=tint(MARK, 0.85))
    town(c, 5.2, 0, "particles", "N", "")
    town(c, 0, -2.6, "gas volume", "V", "L", dash="dashed")
    a, b = 5.2 - HALF_W - 0.1, HALF_W + 0.1
    for side, over, under in ((-1, "\\div\\, M", "\\times\\, M"), (1, "\\times\\, N_\\mathrm{A}", "\\div\\, N_\\mathrm{A}")):
        left, right = sorted((side * a, side * b))
        c.arrow((left, 0.2), (right, 0.2), color=MARK, width=1.3)
        c.arrow((right, -0.2), (left, -0.2), color=MARK, width=1.3)
        c.label(((left + right) / 2, 0.6), over, pos="center")
        c.label(((left + right) / 2, -0.6), under, pos="center")
    for x, y, z in ((-0.2, -HALF_H - 0.1, -2.6 + HALF_H + 0.1), (0.2, -2.6 + HALF_H + 0.1, -HALF_H - 0.1)):
        c.arrow((x, y), (x, z), color="muted", width=1.1, dash="dashed")
    c.text((0.7, -1.3), "next section", pos="right", gap=0, color="mutedtext")
