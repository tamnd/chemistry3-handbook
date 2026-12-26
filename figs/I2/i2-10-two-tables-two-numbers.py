"""I2, Chapter 10, fig:stb-two-tables. The three steps of nickel(II) with en in two waters: Bjerrum 1945 (1 mol/L of a potassium salt, 30 °C)
and minteq.v4.dat (ionic strength 0, 25 °C). The lengths of the blocks are the logarithms."""
from _i2 import STRUT, page
from _i2_10 import EN
from _i2_constants import BETA

from chb.figlib import FULL, figure, tint

H = 1.75


@figure("i2-10-two-tables-two-numbers", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two long bars, each of three blocks. The upper one is 7.66 and 6.40 and 4.55 long, in all 18.61. The lower one is 7.32, 6.18 and 4.10 "
            "long, in all 17.6.")
def tables(c):
    page(c, FULL, H)
    low = BETA["Ni", "en"]
    second = [low[0], low[1] - low[0], low[2] - low[1]]
    assert abs(sum(EN["Ni"]) - 18.61) < 1e-9 and abs(sum(second) - 17.6) < 0.02
    s = 11.2 / 18.61
    for y, steps, words, total in ((2.35, EN["Ni"], "1 mol/L of a potassium salt, 30 °C", "18.61"), (0.45, second, "ionic strength 0, 25 °C", "17.6")):
        c.text((0.3, y + 1.15), STRUT + words, pos="right", gap=0)
        x = 0.3
        for k, v in enumerate(steps):
            hue = ("#1D4ED8", "#0E7490", "#0F6868")[k]
            c.polygon([(x, y), (x + s * v, y), (x + s * v, y + 0.75), (x, y + 0.75)], fill=tint(hue, 0.8), color=hue, width=1.0)
            c.label((x + s * v / 2, y + 0.375), rf"\log K_{k + 1} = {v:.2f}", pos="center", gap=0)
            x += s * v
        c.label((x + 0.2, y + 0.375), rf"\mathbf{{{total}}}", pos="right", gap=0)
