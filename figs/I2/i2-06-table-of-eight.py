"""I2, Chapter 6, fig:spn-table. Eight salts of 1929 near room temperature: single electrons, spin-only moment, moment measured."""

from _i2_06 import ALUM, CYAN, HUE, MAGNETS, MOMENTS, TWIN, page, say, spin_only
from chb.figlib import FULL, figure

TEX = (("CuSO4.5H2O", r"\mathrm{CuSO_4\cdot 5H_2O}", "Cu(II)", "9"), (TWIN["Ni"], r"\mathrm{(NH_4)_2Ni(SO_4)_2\cdot 6H_2O}", "Ni(II)", "8"), ("KCr(SO4)2.12H2O", r"\mathrm{KCr(SO_4)_2\cdot 12H_2O}", "Cr(III)", "3"),
       (TWIN["Co"], r"\mathrm{(NH_4)_2Co(SO_4)_2\cdot 6H_2O}", "Co(II)", "7"), ("FeSO4.7H2O", r"\mathrm{FeSO_4\cdot 7H_2O}", "Fe(II)", "6"), (TWIN["Mn"], r"\mathrm{(NH_4)_2Mn(SO_4)_2\cdot 6H_2O}", "Mn(II)", "5"),
       (ALUM, r"\mathrm{(NH_4)Fe(SO_4)_2\cdot 12H_2O}", "Fe(III)", "5"), (CYAN, r"\mathrm{K_3[Fe(CN)_6]}", "Fe(III)", "5"))


@figure("i2-06-table-of-eight", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A table with eight salts, the metal, its d electrons, the single electrons, the spin-only moment and the measured moment: copper sulfate 1.73 and 1.93, nickel 2.83 and 3.18, chromium 3.87 and 3.76, cobalt 3.87 and 4.88, "
            "iron(II) 4.90 and 5.20, manganese 5.92 and 5.89, iron(III) alum 5.92 and 5.89, iron(III) with cyanide 1.73 and 2.40.")
def table_of_eight(c):
    page(c, FULL, 2.95)
    xs = (0.2, 5.6, 7.35, 8.8, 10.5, 12.5)
    for x, words in zip(xs, ("salt", "metal", "d", "single", "spin only", "measured"), strict=True):
        say(c, x, 7.1, words, pos="right" if x < 1 else "center", hue="muted")
    c.segment((0.1, 6.8), (13.35, 6.8), width=1.1)
    for k, (salt, tex, metal, d) in enumerate(TEX):
        y = 6.35 - 0.8 * k
        n = MAGNETS[salt][1]
        c.label((0.2, y), tex, pos="right", gap=0)
        for x, words, bold in ((5.6, metal, False), (7.35, d, False), (8.8, str(n), True), (10.5, f"{spin_only(n):.2f}", False), (12.5, f"{MOMENTS[salt][-1]:.2f}", True)):
            say(c, x, y, words, bold=bold, hue=HUE[metal[:2]] if x == 5.6 else "ink")
        c.segment((0.1, y - 0.4), (13.35, y - 0.4), color="light", width=0.7)
