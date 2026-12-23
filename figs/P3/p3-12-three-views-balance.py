"""P3, Chapter 12, fig:ext-three-views-balance. A balance: what you see, what the molecules do, the symbols."""

from _p3_12 import GIBBS, GREY, LEFT, RIGHT, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"


def tube(c, x, y, w, h):
    c.rounded_rect(x, y, x + w, y + h, w / 2 - 0.01, color=GREY, width=1.1, fill=tint(GREY, 0.88))


@figure("p3-12-three-views-balance", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a closed tube of gas at noon and the same tube a day later, unchanged. What the molecules "
            "do: carbon monoxide and water turn into carbon dioxide and hydrogen, and as many turn back. The symbols: the chemical "
            "potentials of both sides have the same sum.")
def views(c):
    page(c, FULL, 2.95)
    for x, t in ((1.9, "You see"), (6.55, "The molecules"), (11.4, "The symbols")):
        words(c, (x, 7.1), t, color="mutedtext")
    for x in (3.75, 9.35):
        c.segment((x, 0.3), (x, 6.8), color="light", width=0.8)
    for x, t in ((0.75, "noon"), (2.25, "a day later")):
        tube(c, x - 0.05, 1.6, 0.85, 4.2)
        words(c, (x + 0.37, 1.15), t, size="footnotesize")
    words(c, (1.9, 0.5), "no net change")
    for k in range(3):
        y = 6.15 - 0.82 * k
        for x, mol in ((4.35, "CO"), (5.2, "H2O")):
            pt.molecule(c, (x, y), mol, r=0.23, show="none")
        for x, mol in ((7.8, "CO2"), (8.7, "H2")):
            pt.molecule(c, (x, y), mol, r=0.23, show="none")
        c.arrow((5.75, y), (7.05, y), color=RIGHT, width=1.2)
        y -= 2.75
        for x, mol in ((4.35, "CO"), (5.2, "H2O")):
            pt.molecule(c, (x, y), mol, r=0.23, show="none")
        for x, mol in ((7.8, "CO2"), (8.7, "H2")):
            pt.molecule(c, (x, y), mol, r=0.23, show="none")
        c.arrow((7.05, y), (5.75, y), color=LEFT, width=1.2)
    words(c, (6.55, 0.45), "as many each way")
    c.text((11.4, 5.3), "$\\mu(\\mathrm{CO}) + \\mu(\\mathrm{H_2O})$", color=LEFT)
    c.text((11.4, 4.45), "$=$")
    c.text((11.4, 3.6), "$\\mu(\\mathrm{CO_2}) + \\mu(\\mathrm{H_2})$", color=RIGHT)
    c.text((11.4, 1.9), "$\\sum\\nu_\\mathrm{B}\\,\\mu_\\mathrm{B} = 0$", color=GIBBS)
