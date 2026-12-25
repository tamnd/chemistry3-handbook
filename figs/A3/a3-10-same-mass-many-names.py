"""A3, Chapter 10: same mass many names."""

from _a3_10 import ANALYTE, GREY, METAL, WRONG, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-same-mass-many-names", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three cards. The formula C6H12O6 with 180.0634 stands for glucose, fructose and galactose. C7H14O2 with 130.0994 "
            "stands for the scent of a banana and a scent of pear drops. C12H22O11 with 342.1162 stands for table sugar and milk "
            "sugar.")
def same_mass_many_names(c):
    page(c, FULL, 2.35)
    cards = ((r"$\mathrm{C_6H_{12}O_6}$", "180.0634", ["glucose", "fructose", "galactose"]),
             (r"$\mathrm{C_7H_{14}O_2}$", "130.0994", ["scent of banana", "scent of pear drops"]),
             (r"$\mathrm{C_{12}H_{22}O_{11}}$", "342.1162", ["table sugar", "milk sugar"]))
    for k, (f, m, names) in enumerate(cards):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.05, 3.55, x + 2.05, 5.7, 0.15, fill=tint(ANALYTE, 0.88), color=ANALYTE, width=1.0)
        words(c, x, 5.2, f)
        words(c, x, 4.6, "mass " + m, ANALYTE)
        words(c, x, 4.05, "one line", "mutedtext")
        for j, t in enumerate(names):
            y = 2.35 - 0.62 * j
            c.rounded_rect(x - 1.75, y - 0.25, x + 1.75, y + 0.25, 0.1, fill="white", color=METAL, width=0.8)
            words(c, x, y, t)
        c.arrow((x, 3.45), (x, 2.7), color=GREY, width=1.2)
        words(c, x + 0.2, 3.1, "which one?", WRONG, "right")
