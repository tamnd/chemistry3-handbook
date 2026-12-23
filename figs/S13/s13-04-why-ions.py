"""S13, Chapter 4, fig:iso-why-ions. The plates pull on an ion and not on a whole atom."""

from _s13 import page
from _s13_04 import LIGHT, atom

from chb.figlib import FULL, figure, tint

PLUS, MINUS = "#BE123C", "#1D4ED8"


@figure("s13-04-why-ions", size=(FULL, 2.0), kind="drawing",
        alt="Two pairs of plates, one plate with plus and one with minus. Between the first pair a whole atom stands still. Between the second pair "
            "an atom that has lost one electron has the charge plus one, and it flies toward the minus plate.")
def plates(c):
    page(c, FULL, 2.0)
    for x, charge, words in ((0.7, 0, "a whole atom: no pull"), (7.4, 1, "one electron less: a pull")):
        for u, sign, ink in ((x, "+", PLUS), (x + 5.0, "-", MINUS)):
            c.path([(u, 1.2), (u + 0.35, 1.2), (u + 0.35, 4.2), (u, 4.2)], closed=True, color=ink, width=1.0, fill=tint(ink, 0.7))
            for y in (1.7, 2.7, 3.7):
                c.label((u + 0.175, y), sign, pos="center", color=ink)
        atom(c, x + 1.8, 2.7, 0.46, LIGHT, "20")
        if charge:
            c.label((x + 2.25, 3.2), "+", pos="center", color=PLUS, size="large")
            c.arrow((x + 2.45, 2.7), (x + 4.7, 2.7), color=PLUS, width=1.6)
        c.text((x + 2.67, 0.55), words, pos="center")
