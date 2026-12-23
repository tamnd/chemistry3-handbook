"""A1, Chapter 3, fig:std-lie. A page of a notebook about an acid and sodium carbonate, with one mistake in it."""

from _a1_03 import STRUT, page

from chb.figlib import FULL, figure

G, ML, DRY, WET = 0.1655, 26.70, 105.99, 124.00
assert round(2000 * G / DRY / ML, 4) == 0.1170 and round(2000 * G / WET / ML, 4) == 0.1000


@figure("a1-03-problem-lie-three", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A page of a notebook with holes at its edge. The acid against sodium carbonate. From the jar with the label Na2CO3 with one H2O: 0.1655 g. Molar mass of sodium carbonate: 105.99 g/mol. "
            "Acid to the end point: 26.70 mL. Two protons for one carbonate. c = 0.1170 mol/L. A remark: the maker says 0.1000, so the maker is wrong.")
def lie(c):
    page(c, FULL, 2.05)
    c.polygon([(1.6, 0.1), (11.9, 0.1), (11.9, 5.1), (1.6, 5.1)], fill="#FFFEF7", color="muted", width=0.9)
    for i in range(8):
        c.segment((2.5, 0.56 + 0.56 * i), (11.6, 0.56 + 0.56 * i), color="#D6E4F0", width=0.7)
        c.circle((1.95, 0.56 + 0.57 * i), 0.1, n=18, fill="white", color="muted", width=0.7)
    c.segment((2.35, 0.1), (2.35, 5.1), color="#F0B6B6", width=0.8)
    for k, t in enumerate(("\\textbf{The acid against sodium carbonate}", "From the jar ``Na$_2$CO$_3\\cdot$H$_2$O'': \\quad 0.1655 g", "Sodium carbonate: \\quad 105.99 g/mol",
                           "Acid to the end point: \\quad 26.70 mL", "One carbonate takes two protons.", "$c = 2 \\times 1.5615 \\ \\mathrm{mmol} / 26.70 \\ \\mathrm{mL} = 0.1170$ mol/L",
                           "The maker says 0.1000. The maker is wrong.")):
        c.text((2.55, 4.7 - 0.56 * k), STRUT + t, pos="right", color="ink" if k != 6 else "#1D4ED8")
