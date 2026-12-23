"""A1, Chapter 9, fig:grv-steps. The mass of calcium oxalate with one water against the temperature, in three steps."""

from _a1_09 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.85
MOLAR = {"CaC2O4.H2O": 146.11, "CaC2O4": 128.10, "CaCO3": 100.09, "CaO": 56.08}
MASS = [17.61 * m / MOLAR["CaC2O4.H2O"] for m in MOLAR.values()]
assert [round(m, 2) for m in MASS] == [17.61, 15.44, 12.06, 6.76]
STEPS = ((100, 250), (350, 550), (600, 800))


def smooth(u):
    return u * u * (3 - 2 * u)


def mass(t):
    out = MASS[0]
    for (a, b), m, n in zip(STEPS, MASS, MASS[1:], strict=False):
        out -= (m - n) * smooth(min(1, max(0, (t - a) / (b - a))))
    return out


@figure("a1-09-mass-against-heat", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of mass against temperature with four flat pieces and three slopes. 17.61 milligrams, calcium oxalate with one water, then 15.44, calcium oxalate, from 250 degrees; 12.06, calcium carbonate, from "
            "550 degrees; 6.76, calcium oxide, from 800 degrees. At the slopes water, carbon monoxide and carbon dioxide leave.")
def steps(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 1000), (0, 20), box=(1.2, 1.1, 12.9, 6.3))
    f.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 5, 10, 15, 20), grid=True)
    c.text((1.3, 6.75), STRUT + "mass, mg", pos="right", color="mutedtext")
    c.text((7.0, 0.3), STRUT + "temperature, °C", color="mutedtext")
    f.curve(mass, 20, 1000, color=ANALYTE, width=1.9)
    for t, m, words, side in ((10, MASS[0], r"17.61: $\mathrm{CaC_2O_4\cdot H_2O}$", "right"), (262, MASS[1], r"15.44: $\mathrm{CaC_2O_4}$", "right"), (545, MASS[2], r"12.06: $\mathrm{CaCO_3}$", "right"),
                              (805, MASS[3], r"6.76: $\mathrm{CaO}$", "right")):
        c.text((f(t, m)[0], f(t, m)[1] + 0.3), STRUT + words, pos=side)
    for (a, b), m, n, gas in zip(STEPS, MASS, MASS[1:], (r"\mathrm{H_2O}", r"\mathrm{CO}", r"\mathrm{CO_2}"), strict=False):
        p = f((a + b) / 2, (m + n) / 2)
        c.text((p[0] - 0.35, p[1] - 0.42), f"$-\\,{gas}$", pos="left", color=TITRANT)
