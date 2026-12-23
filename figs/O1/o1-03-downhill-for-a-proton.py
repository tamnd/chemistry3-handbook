"""O1, Chapter 3, fig:whe-downhill. Eight places for a proton on one scale of energy, with one step down and one step up."""

import math

from _o1_03 import RIGHT, WRONG, page, words
from _o1_numbers import PKA, constant

from chb.figlib import FULL, figure

H = 3.6
UNIT = 8.314462618e-3 * 298.15 * math.log(10)
RUNGS = [("oxonium", r"$\mathrm{H_3O^+}$", r"$\mathrm{H_2O}$"), ("ethanoic acid", r"$\mathrm{CH_3COOH}$", r"$\mathrm{CH_3COO^-}$"),
         ("carbon dioxide in water", r"$\mathrm{CO_2 + H_2O}$", r"$\mathrm{HCO_3^-}$"), ("phenol", r"$\mathrm{C_6H_5OH}$", r"$\mathrm{C_6H_5O^-}$"),
         ("water", r"$\mathrm{H_2O}$", r"$\mathrm{OH^-}$"), ("ethanol", r"$\mathrm{CH_3CH_2OH}$", r"$\mathrm{CH_3CH_2O^-}$"),
         ("ethyne", r"$\mathrm{HC{\equiv}CH}$", r"$\mathrm{HC{\equiv}C^-}$"), ("ammonia", r"$\mathrm{NH_3}$", r"$\mathrm{NH_2^-}$")]
P = lambda n: PKA[n][0]
assert constant("ethanoic acid", "carbon dioxide in water") > 1 > constant("phenol", "carbon dioxide in water") and round(UNIT, 1) == 5.7


@figure("o1-03-downhill-for-a-proton", size=(FULL, H), kind="energy-profile",
        alt="Eight rungs from top to bottom with the pKa of each acid: " + ", ".join(f"{n} {P(n):g}" for n, _, _ in RUNGS) + ". The acid stands on the left of "
            "its rung and the base on the right. A solid arrow goes from the rung of ethanoic acid down to the rung of carbon dioxide. A dashed arrow with a "
            "cross goes from the rung of phenol up to it. An axis on the left has the energy from 0 to 200 kJ/mol, downwards.")
def rungs(c):
    page(c, FULL, H)
    def at(v):
        return 7.85 - 0.212 * v
    c.path([(1.2, at(-0.8)), (1.2, at(36.5))], color="ink", width=0.9, arrow="->")
    for e in range(0, 201, 50):
        c.segment((1.12, at(e / UNIT)), (1.28, at(e / UNIT)), color="ink", width=0.8)
        words(c, 1.0, at(e / UNIT), f"${-e}$" if e else "$0$", "ink", "left")
    words(c, 0.15, 8.75, "energy of the proton in kJ/mol", "mutedtext", "right")
    words(c, 5.0, 8.75, "acid", "mutedtext")
    words(c, 6.95, 8.75, r"$\mathrm{p}K_\mathrm{a}$", "mutedtext")
    words(c, 8.9, 8.75, "base", "mutedtext")
    for n, a, b in RUNGS:
        y = at(P(n))
        c.segment((6.05, y), (6.5, y), color="ink", width=1.8)
        c.segment((7.4, y), (7.85, y), color="ink", width=1.8)
        words(c, 5.9, y, a, "ink", "left")
        words(c, 8.0, y, b, "ink", "right")
        words(c, 6.95, y, f"${P(n):.0f}$" if P(n) > 20 or P(n) == 0 else f"${P(n):.1f}$" if n == "ethanol" else f"${P(n):.2f}$")
    acid, soda, phenol = at(P("ethanoic acid")), at(P("carbon dioxide in water")), at(P("phenol"))
    c.path([(9.85, acid), (10.55, acid), (10.55, soda), (9.65, soda)], color=RIGHT, width=1.4, arrow="->")
    words(c, 10.75, (acid + soda) / 2, "down: it goes", RIGHT, "right")
    c.path([(9.75, phenol), (10.55, phenol), (10.55, soda - 0.12), (9.65, soda - 0.12)], color=WRONG, width=1.2, dash="dashed", arrow="->")
    words(c, 10.75, (phenol + soda) / 2 - 0.1, "up: it stays", WRONG, "right")
