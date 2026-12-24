"""P7, Chapter 1, fig:mob-race-of-an-hour. The way of nine ions in one hour at 1 V/cm."""

from _p7 import ANION, CATION, STRUT, ion, page
from _p7_numbers import MOLAR, F

from chb.figlib import BACK, FULL, figure

LITHIUM = 38.6           # 1e-4 S m^2/mol at 25 degrees Celsius, from the page of refs/wikipediamolarconductivity2026
TEX = {"H+": r"\mathrm{H^+}", "K+": r"\mathrm{K^+}", "Ag+": r"\mathrm{Ag^+}", "Na+": r"\mathrm{Na^+}", "Li+": r"\mathrm{Li^+}",
       "OH-": r"\mathrm{OH^-}", "Cl-": r"\mathrm{Cl^-}", "NO3-": r"\mathrm{NO_3^-}", "Ac-": r"\mathrm{CH_3COO^-}"}
LANES = ("H+", "K+", "Ag+", "Na+", "Li+", "OH-", "Cl-", "NO3-", "Ac-")


def way(name):
    """In centimetres after one hour in a field of 100 V/m."""
    return 100 * 3600 * 100 * {**MOLAR, "Li+": LITHIUM}[name] * 1e-4 / F


assert [round(way(n), 1) for n in LANES] == [13.1, 2.8, 2.4, 1.9, 1.4, 7.2, 2.8, 2.6, 1.5]


@figure("p7-01-race-of-an-hour", size=(FULL, 3.1), kind="drawing",
        alt="Nine lanes with a scale in centimetres from 0 to 14. In one hour at one volt per centimetre the hydrogen ion comes "
            "13.1 centimetres far, hydroxide 7.2, chloride and potassium 2.8, nitrate 2.6, silver 2.4, sodium 1.9, ethanoate "
            "1.5 and lithium 1.4.")
def race(c):
    page(c, FULL, 3.1)
    x0, k, y0, step = 2.0, 0.745, 1.15, 0.67
    for t in range(0, 15, 2):
        c.segment((x0 + k * t, y0), (x0 + k * t, y0 + 9 * step), color="light", width=0.5, layer=BACK)
        c.text((x0 + k * t, y0 - 0.08), STRUT + str(t), pos="below", gap=0)
    c.text((x0 + 7 * k, 0.3), STRUT + "way in one hour, in cm")
    for j, name in enumerate(LANES):
        y = y0 + step * (8.5 - j)
        plus = name.endswith("+")
        colour = CATION if plus else ANION
        c.label((x0 - 0.2, y), TEX[name], pos="left", color=colour)
        x = x0 + k * way(name)
        c.segment((x0, y), (x - 0.2, y), color=colour, width=1.6, dash="solid" if plus else "dashed")
        ion(c, x, y, 1 if plus else -1, 0.2)
        if name in ("H+", "OH-"):
            c.text((x - 0.1, y + 0.1), STRUT + f"{way(name):.1f} cm", pos="above left", gap=2)
    c.segment((x0, y0 - 0.02), (x0, y0 + 9 * step), width=1.2)
