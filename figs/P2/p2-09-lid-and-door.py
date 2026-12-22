"""P2, Chapter 9, fig:buf-lid-and-door. What 10 mmol/L of strong acid does to the two partners of the blood, with a lid and with an open door."""

import math

from _p2_09 import ACID, BASE, KPA, PK_BLOOD, S_KPA

from chb.figlib import FULL, figure, tint

B, S, X = 24.0, S_KPA * 40 * KPA, 10.0
CASES = (("before", B, S), ("with a lid", B - X, S + X), ("with an open door", B - X, S))
PH = [PK_BLOOD + math.log10(b / s) for _, b, s in CASES]
assert round(S, 2) == 1.23 and [round(p, 2) for p in PH] == [7.40, 6.20, 7.16], PH
assert round((B + S) / S, 1) == 20.5 and round(PH[0] - PH[2], 2) == 0.23
H = 0.19


@figure("p2-09-lid-and-door", size=(FULL, 2.1), kind="graph",
        alt="Three pairs of bars in mmol/L. Before: 24 of hydrogencarbonate and 1.23 of carbon dioxide, pH 7.40. With a lid, after 10 of acid: 14 and "
            "11.23, pH 6.20. With an open door: 14 and 1.23, pH 7.16, because the new carbon dioxide has left.")
def lid_and_door(c):
    for k, (name, b, s) in enumerate(CASES):
        x0 = 6.6 * k
        c.segment((x0, 0), (x0 + 4.4, 0), width=0.9)
        for j, (label, v, col) in enumerate((("\\mathrm{HCO_3^-}", b, BASE), ("\\mathrm{CO_2}", s, ACID))):
            x = x0 + 0.4 + 2.1 * j
            c.path([(x, 0), (x + 1.5, 0), (x + 1.5, H * v), (x, H * v)], closed=True, fill=tint(col, 0.45), color="ink", width=0.7)
            c.text((x + 0.75, H * v), f"{v:.0f}" if j == 0 else f"{v:.2f}", pos="above", gap=3)
            c.label((x + 0.75, 0), label, pos="below", gap=4, tick=True)
        if k == 2:
            x = x0 + 2.5
            c.path([(x, H * s + 0.75), (x + 1.5, H * s + 0.75), (x + 1.5, H * (s + X) + 0.75), (x, H * (s + X) + 0.75)], closed=True, color=ACID,
                   dash="dashed", width=0.9)
            c.arrow((x + 1.6, 1.95), (x + 2.8, 1.95), color=ACID, width=1.2)
            c.text((x + 0.75, 2.25), "10", pos="center", color=ACID)
            c.text((x + 0.75, 1.65), "gone", pos="center", color=ACID)
        c.text((x0 + 2.2, 6.2), name, pos="center")
        c.label((x0 + 2.2, 5.45), f"\\mathrm{{pH}}\\ {PH[k]:.2f}", pos="center")
    c.view(-0.1, 18.7, -0.95, 6.5)
