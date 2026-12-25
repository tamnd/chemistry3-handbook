"""I2, Chapter 6, fig:spn-hundred. Ten salts of the tables of 1929 with a blank for the moment."""

from _i2_06 import MAGNETS, TWIN, page, say
from chb.figlib import FULL, figure

TEN = (("CuSO4.5H2O", r"\mathrm{CuSO_4\cdot 5H_2O}"), (TWIN["Ni"], r"\mathrm{(NH_4)_2Ni(SO_4)_2\cdot 6H_2O}"), ("NiSO4.7H2O", r"\mathrm{NiSO_4\cdot 7H_2O}"), ("KCr(SO4)2.12H2O", r"\mathrm{KCr(SO_4)_2\cdot 12H_2O}"),
       (TWIN["Co"], r"\mathrm{(NH_4)_2Co(SO_4)_2\cdot 6H_2O}"), ("CoSO4.7H2O", r"\mathrm{CoSO_4\cdot 7H_2O}"), ("FeSO4.7H2O", r"\mathrm{FeSO_4\cdot 7H_2O}"), (TWIN["Fe"], r"\mathrm{(NH_4)_2Fe(SO_4)_2\cdot 6H_2O}"),
       (TWIN["Mn"], r"\mathrm{(NH_4)_2Mn(SO_4)_2\cdot 6H_2O}"), ("Gd2(SO4)3.8H2O", r"\mathrm{\frac{1}{2}\,Gd_2(SO_4)_3\cdot 8H_2O}"))


@figure("i2-06-a-hundred-years-of-moments", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A table to fill. Ten salts with their temperature in kelvin, the susceptibility of one gram in millionths of a cubic centimetre, the mass of one mole and the correction for closed shells. The last two columns, moment and single "
            "electrons, are empty.")
def a_hundred_years_of_moments(c):
    page(c, FULL, 3.55)
    xs = (0.2, 5.75, 7.35, 8.85, 10.2, 11.45, 12.75)
    for x, words in zip(xs, ("salt with one ion of metal", r"$T$ in K", r"$\chi_\mathrm{g}$", "g/mol", "closed", "moment", "single"), strict=True):
        say(c, x, 8.6, words, pos="right" if x < 1 else "center", hue="muted")
    c.segment((0.1, 8.25), (13.35, 8.25), width=1.1)
    for k, (salt, tex) in enumerate(TEN):
        y = 7.8 - 0.78 * k
        mass, _, closed, rows = MAGNETS[salt]
        c.label((0.2, y), tex, pos="right", gap=0)
        for x, words in zip(xs[1:5], (f"{rows[-1][0]:.1f}", f"{rows[-1][1]:.1f}", f"{mass:.1f}", f"−{-closed}"), strict=True):
            say(c, x, y, words)
        for x in xs[5:]:
            c.segment((x - 0.5, y - 0.2), (x + 0.5, y - 0.2), color="muted", width=0.9)
        c.segment((0.1, y - 0.39), (13.35, y - 0.39), color="light", width=0.7)
