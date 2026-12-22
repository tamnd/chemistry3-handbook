"""P2, Chapter 9, fig:buf-blood-ratios. The two partners of the blood in the four cases of the example, and the pH that they give."""

import math

from _p2_09 import ACID, BASE, PK_BLOOD, S_KPA

from chb.figlib import FULL, figure, tint

CASES = (("at rest", 24, 5.33, "7.40"), ("a sick lung", 24, 8.00, "7.22"), ("Everest, lungs only", 24, 1.77, "7.87"),
         ("Everest, kidneys too", 8.0, 1.77, "7.40"))
CO2 = [round(S_KPA * p, 2) for _, _, p, _ in CASES]      # with two decimals, as the example takes them
assert CO2 == [1.23, 1.84, 0.41, 0.41]
assert [f"{PK_BLOOD + math.log10(b / s):.2f}" for (_, b, _, _), s in zip(CASES, CO2, strict=True)] == [w for _, _, _, w in CASES]
RATIO = [b / s for (_, b, _, _), s in zip(CASES, CO2, strict=True)]
assert [round(r, 1) for r in RATIO] == [19.5, 13.0, 58.5, 19.5], RATIO
L = 0.30                                               # units of the drawing for 1 mmol/L


@figure("p2-09-blood-ratios", size=(FULL, 2.2), kind="graph",
        alt="Four rows. Each has a long bar for the hydrogencarbonate and a short bar for the dissolved carbon dioxide, on one scale. At rest 24 and "
            "1.23 mmol/L give pH 7.40. A sick lung with 24 and 1.84 gives 7.22. On Everest 24 and 0.41 would give 7.87, and 8.0 and 0.41 give 7.40.")
def blood_ratios(c):
    for k, ((name, base, _, ph), s) in enumerate(zip(CASES, CO2, strict=True)):
        y = 5.4 - 1.75 * k
        c.text((-0.3, y), name, pos="left", gap=0)
        c.path([(0, y + 0.05), (L * base, y + 0.05), (L * base, y + 0.6), (0, y + 0.6)], closed=True, fill=tint(BASE, 0.45), color="ink", width=0.7)
        c.path([(0, y - 0.6), (L * s, y - 0.6), (L * s, y - 0.05), (0, y - 0.05)], closed=True, fill=tint(ACID, 0.25), color="ink", width=0.7)
        c.text((L * base + 0.2, y + 0.33), f"{base:.0f}" if base > 10 else f"{base:.1f}", pos="right", gap=0)
        c.text((L * s + 0.2, y - 0.33), f"{s:.2f}", pos="right", gap=0)
        c.text((10.9, y), f"{RATIO[k]:.1f} to 1", pos="center")
        c.text((13.6, y), ph, pos="center")
    c.label((3.6, 6.6), "\\mathrm{HCO_3^-}", pos="center", color=BASE)
    c.label((0.8, 6.6), "\\mathrm{CO_2}", pos="center", color=ACID)
    c.text((6.0, 6.6), "in mmol/L", pos="center")
    c.text((10.9, 6.6), "ratio", pos="center")
    c.label((13.6, 6.6), "\\mathrm{pH}", pos="center")
    c.view(-6.0, 14.6, -0.6, 7.0)
