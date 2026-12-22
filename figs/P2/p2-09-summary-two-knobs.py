"""P2, Chapter 9, fig:buf-summary-two-knobs. The ratio sets the pH, and the amount sets how much acid goes in."""

import math

from _p2_09 import ACID, BASE, beta

from chb.figlib import FULL, figure, tint

RATIOS = ((10, 1), (1, 1), (1, 10))                    # acid to base
TOTALS = (0.05, 0.20)                                  # mol/L of both together
PHS = [4.76 + math.log10(b / a) for a, b in RATIOS]
BETA = [[1000 * beta(t, p) for p in PHS] for t in TOTALS]
assert [round(p, 2) for p in PHS] == [3.76, 4.76, 5.76]
assert [[round(x) for x in row] for row in BETA] == [[10, 29, 10], [38, 115, 38]], BETA


@figure("p2-09-summary-two-knobs", size=(FULL, 3.0), kind="drawing",
        alt="Six beakers in two rows and three columns. From left to right the ratio of base to acid goes from 1 to 10 over 1 "
            "to 1 to 10 to 1, and the pH from 3.76 over 4.76 to 5.76 in both rows. The upper row has four times more of both "
            "partners. The capacity is 38, 115 and 38 mmol/L in the upper row and 10, 29 and 10 in the lower row.")
def summary_two_knobs(c):
    for j, t in enumerate(TOTALS):
        for k, (a, b) in enumerate(RATIOS):
            x, y, w = 4.6 * k, 3.5 * j, 3.0
            c.path([(x, y + 2.5), (x, y), (x + w, y), (x + w, y + 2.5)], width=1.0)
            high = 2.2 * t / TOTALS[-1]
            cut = x + w * a / (a + b)
            c.path([(x, y), (cut, y), (cut, y + high), (x, y + high)], closed=True, fill=tint(ACID, 0.4), width=0)
            c.path([(cut, y), (x + w, y), (x + w, y + high), (cut, y + high)], closed=True, fill=tint(BASE, 0.4), width=0)
            c.path([(x, y + 2.5), (x, y), (x + w, y), (x + w, y + 2.5)], width=1.0)
            c.label((x + w / 2, y + 2.5), f"\\beta = {BETA[j][k]:.0f}\\ \\mathrm{{mmol/L}}", pos="above", gap=0, tick=True)
    for k, p in enumerate(PHS):
        c.label((4.6 * k + 1.5, -0.1), f"\\mathrm{{pH}}\\ {p:.2f}", pos="below", gap=2)
    c.arrow((0, -1.25), (12.2, -1.25), width=1.2, color="accent")
    c.text((6.1, -1.35), "more base for each acid", pos="below", gap=1, tick=True)
    c.arrow((13.0, 0.2), (13.0, 5.9), width=1.2, color="accent")
    c.text((13.2, 3.0), "more of both", pos="right", gap=1, tick=True)
    c.path([(13.6, 5.5), (14.0, 5.5), (14.0, 5.9), (13.6, 5.9)], closed=True, fill=tint(ACID, 0.4), width=0.6)
    c.text((14.1, 5.7), "acid", pos="right", gap=1, tick=True)
    c.path([(13.6, 4.8), (14.0, 4.8), (14.0, 5.2), (13.6, 5.2)], closed=True, fill=tint(BASE, 0.4), width=0.6)
    c.text((14.1, 5.0), "base", pos="right", gap=1, tick=True)
    c.view(-0.3, 16.5, -2.1, 6.7)
