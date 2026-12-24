"""I2, Chapter 4, fig:cfs-come-near. Six charges come to a nickel ion: the gap grows with the distance to the power -5."""

from _i2_04 import AIMS, BETWEEN, SIX, digits, energies, page
from _i2_numbers import GAP, KJ
from chb.figlib import FULL, figure

FAR, NEAR = (400, 300, 250, 205), 205


def gap(pm):
    return GAP["[Ni(H2O)6]2+"][0] * (NEAR / pm) ** 5


@figure("i2-04-charges-come-near", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Four steps. Six charges stand at 400, 300, 250 and 205 pm from the metal. The two groups of levels are together at 400 pm, with a gap of 300 per "
            "centimetre, and go apart: 1270 at 300 pm, 3150 at 250 pm and 8500 at 205 pm. Two levels go up, three go down.")
def charges_come_near(c):
    page(c, FULL, 2.7)
    six = energies(SIX)
    x, y, k = {}, 4.2, 3.7 / 8500
    c.segment((0.9, y), (12.4, y), color="light", width=0.9, dash="dashed")
    for i, pm in enumerate(FAR):
        x[pm] = 1.9 + 3.15 * i
        up, low = y + k * gap(pm) * six["z2"], y + k * gap(pm) * six["xy"]
        for n, h, hue in ((2, up, AIMS), (3, low, BETWEEN)):
            for j in range(n):
                a = x[pm] + (j - n / 2) * 0.55 + 0.05
                c.segment((a, h), (a + 0.45, h), color=hue, width=2.2)
        c.text((x[pm], 2.15), r"\strut " + f"{pm} pm", gap=0)
        number = round(gap(pm), -1 if pm > NEAR else 0)
        c.text((x[pm], 1.7), r"\strut " + digits(number) + r" cm$^{-1}$", gap=0, color="muted")
        r = 0.56 * pm / 400
        c.circle((x[pm], 0.76), 0.07, fill="ink", color="ink", width=0.5)
        for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.circle((x[pm] + r * u, 0.76 + r * v), 0.09, fill="#BFDBFE", color="#1D4ED8", width=1.0)
    for i, pm in enumerate(FAR[1:]):
        before = FAR[i]
        for name, hue in (("z2", AIMS), ("xy", BETWEEN)):
            c.segment((x[before] + 0.95, y + k * gap(before) * six[name]), (x[pm] - 0.95, y + k * gap(pm) * six[name]), color=hue, width=0.8, dash="dashed")
    assert [round(gap(p)) for p in FAR] == [301, 1266, 3151, 8500] and abs(8500 * KJ - 101.7) < 0.05
    c.text((12.5, y), "mean", pos="right", gap=0, color="muted")
