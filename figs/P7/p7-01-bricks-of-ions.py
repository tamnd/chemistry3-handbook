"""P7, Chapter 1, fig:mob-bricks-of-ions. Four limits as walls of two bricks."""

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_numbers import MOLAR

from chb.figlib import FULL, figure

WALLS = (("Na+", "Cl-", r"\mathrm{NaCl}"), ("H+", "Cl-", r"\mathrm{HCl}"), ("Na+", "Ac-", r"\mathrm{CH_3COONa}"), ("H+", "Ac-", r"\mathrm{CH_3COOH}"))
TEX = {"Na+": r"\mathrm{Na^+}", "H+": r"\mathrm{H^+}", "Cl-": r"\mathrm{Cl^-}", "Ac-": r"\mathrm{CH_3COO^-}"}
SUMS = [round(MOLAR[a] + MOLAR[b], 1) for a, b, _ in WALLS]
assert SUMS == [126.4, 425.5, 91.7, 390.8]


@figure("p7-01-bricks-of-ions", size=(FULL, 3.3), kind="drawing",
        alt="Four columns, each made of two bricks whose heights are the molar conductivities of the ions. Sodium chloride is "
            "50.9 plus 75.5, together 126.4. Hydrochloric acid is 350 plus 75.5, together 425.5. Sodium ethanoate is 50.9 plus "
            "40.8, together 91.7. Ethanoic acid is 350 plus 40.8, together 390.8.")
def bricks(c):
    page(c, FULL, 3.3)
    k, y0 = 6.1 / 425.5, 1.05
    for j, ((a, b, name), total) in enumerate(zip(WALLS, SUMS, strict=True)):
        x0 = 0.55 + 3.35 * j
        x1, m = x0 + 1.35, x0 + 0.675
        y1, y2 = y0 + k * MOLAR[b], y0 + k * total
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=ANION, width=0.9, fill=tint(ANION, 0.82))
        c.path([(x0, y1), (x1, y1), (x1, y2), (x0, y2)], closed=True, color=CATION, width=0.9, fill=tint(CATION, 0.82))
        c.label((m, (y0 + y1) / 2), f"{MOLAR[b]:g}", pos="center")
        c.label((m, (y1 + y2) / 2), f"{MOLAR[a]:g}", pos="center")
        c.label((x1, (y0 + y1) / 2), TEX[b], pos="right", color=ANION, gap=3)
        c.label((x1, (y1 + y2) / 2), TEX[a], pos="right", color=CATION, gap=3)
        c.text((m, y2), STRUT + f"{total:.1f}", pos="above", gap=1)
        c.label((m, y0 - 0.42), name, pos="center")
    c.segment((0.1, y0), (13.3, y0), width=0.8)
