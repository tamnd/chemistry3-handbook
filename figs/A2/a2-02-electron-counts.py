"""A2, Chapter 2, fig:mas-electron. The exact mass of the ion of carbon dioxide as a sum."""

from _a2_02 import FULL, GREY, MASS, STRUT, balls, electron, exact, figure, page, plus
from _a2_numbers import ELECTRON


@figure("a2-02-electron-counts", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A sum in three rows. One carbon atom has 12.00000 u. Two oxygen atoms have 31.98983 u. Less one electron with 0.00055 u. "
            "The sum below the line is 43.98928 u, the exact mass of the ion.")
def electron_counts(c):
    page(c, FULL, 2.6)
    rows = (("one carbon atom", f"{exact('C'):.5f}", ""), ("two oxygen atoms", f"{exact('O2'):.5f}", "$+$"), ("one electron", f"{ELECTRON:.5f}", "$-$"))
    from chb.figlib import elements
    for k, (words, number, how) in enumerate(rows):
        y = 5.75 - 1.25 * k
        if k == 0:
            elements.atom(c, (1.8, y), "C", 0.42, "none")
        elif k == 1:
            for x in (1.35, 2.25):
                elements.atom(c, (x, y), "O", 0.42, "none")
        else:
            electron(c, 1.8, y, 0.2)
        c.text((3.4, y), STRUT + words, pos="right", gap=0)
        c.text((8.1, y), STRUT + how, size="large")
        c.text((11.2, y), STRUT + number, pos="left", gap=0, size="large")
        c.text((11.45, y), STRUT + "u", pos="right", gap=0, color="mutedtext")
    c.segment((7.7, 2.45), (12.0, 2.45), color="ink", width=1.0)
    c.text((11.2, 1.75), STRUT + f"{exact('CO2', True):.5f}", pos="left", gap=0, size="large", color=MASS)
    c.text((11.45, 1.75), STRUT + "u", pos="right", gap=0, color="mutedtext")
    balls(c, "carbon-dioxide", 1.8, 1.75, 0.42)
    plus(c, 2.75, 2.25, 0.19, colour=MASS)
    c.text((3.4, 1.75), STRUT + "the ion", pos="right", gap=0, color=MASS)
    c.text((8.1, 0.6), STRUT + "without the third row it would be 43.98983", color="mutedtext")
