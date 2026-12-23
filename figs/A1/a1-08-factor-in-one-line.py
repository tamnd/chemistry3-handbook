"""A1, Chapter 8, fig:rdx-factor. Three titrations in one line each: the factor from the electrons, and the balanced equation under it."""

from _a1_08 import ANALYTE, STRUT, TITRANT, W, ce, electron, equation, page, row

from chb.figlib import FULL, figure

H = 2.95
ROWS = ((ce("MnO4^-"), 5, "permanganate", ce("Fe^2+"), "iron(II)", equation({"MnO4^-": 1, "Fe^2+": 5, "H^+": 8}, {"Mn^2+": 1, "Fe^3+": 5, "H2O": 4})),
        (ce("Cr2O7^2-"), 6, "dichromate", ce("Fe^2+"), "iron(II)", equation({"Cr2O7^2-": 1, "Fe^2+": 6, "H^+": 14}, {"Cr^3+": 2, "Fe^3+": 6, "H2O": 7})),
        (ce("I2"), 2, "iodine", ce("S2O3^2-"), "thiosulfate", equation({"I2": 1, "S2O3^2-": 2}, {"I^-": 2, "S4O6^2-": 1})))


@figure("a1-08-factor-in-one-line", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows. Permanganate takes 5 electrons and iron(II) gives 1, factor 5. Dichromate takes 6 and iron(II) gives 1, factor 6. Iodine takes 2 and "
            "thiosulfate gives 1, factor 2. Under each row stands the balanced equation with the same factor.")
def factor(c):
    page(c, FULL, H)
    for k, (first, z, name, last, other, whole) in enumerate(ROWS):
        y = 6.75 - 2.42 * k
        c.text((0.2, y), STRUT + name, pos="right", color=TITRANT)
        c.text((3.3, y), first, color=TITRANT)
        row(c, 5.25, y, z, full=False)
        c.text((7.0, y), STRUT + f"takes {z}", color="mutedtext")
        c.text((8.15, y), last, color=ANALYTE)
        electron(c, 9.05, y)
        c.text((9.95, y), STRUT + "gives 1", color="mutedtext")
        c.rounded_rect(11.05, y - 0.36, W - 0.1, y + 0.36, 0.1, color="ink", width=1.0)
        c.text((12.2, y), STRUT + f"${z}/1 = {z}$")
        c.text((0.2, y - 0.88), whole, pos="right")
        if k < 2:
            c.segment((0.2, y - 1.5), (W - 0.1, y - 1.5), color="light", width=0.8)
