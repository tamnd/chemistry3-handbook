"""P2, Chapter 8, fig:pro-rain. One CO2 among about 2,350 molecules of air, a drop of rain, and its place on the pH scale."""

import math

from _p2_08 import ACID, KW, PKA, PROTON

from chb.figlib import FULL, figure, tint

AIR, HENRY = 425.14e-6, 0.034                          # lan2026, September 2026; mol/(L bar), from wagman1968
CO2 = AIR * HENRY                                      # mol/L, in air at 1 bar
RAIN = -math.log10(math.sqrt(10 ** -PKA["CO2"] * CO2 + KW))
assert abs(CO2 - 1.45e-5) < 1e-7 and round(RAIN, 1) == 5.6
COLS, ROWS = 48, 49
assert COLS * ROWS == round(1 / AIR)


@figure("p2-08-rain", size=(FULL, 2.6), kind="drawing", aspect="auto",
        alt="Left: about 2,350 dots, the molecules of a bit of dry air. One of them is marked, and it is carbon dioxide. Middle: "
            "a drop that holds carbon dioxide, hydrogencarbonate and H3O+. Right: a pH scale from 3 to 8. Pure water is "
            "at 7, normal rain at 5.6 and acid rain between 4.2 and 4.4.")
def rain(c):
    hot = (31, 20)
    for i in range(COLS):
        for j in range(ROWS):
            if (i, j) != hot:
                c.circle((0.042 * i, 0.042 * j), 0.0105, n=8, color=None, fill="#9AA5B1")
    x, y = 0.042 * hot[0], 0.042 * hot[1]
    c.circle((x, y), 0.034, n=24, color=None, fill=PROTON)
    c.text((1.0, 2.1), "air, 2,350 molecules", pos="above", tick=True)
    c.label((1.0, -0.04), "\\mathrm{one\\ is\\ CO_2}", pos="below", color=PROTON)
    c.segment((2.02, y), (2.38, y), width=1.1, arrow="->")
    cx, cy, r = 2.92, 0.82, 0.5
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(150, 391, 6)]
    c.path([(cx, cy + 1.02), *pts], closed=True, width=1.0, fill=tint("#3C62A8", 0.86))
    for dy, f, col in ((0.30, "CO_2", "ink"), (0.0, "HCO_3^-", "ink"), (-0.28, "H_3O^+", PROTON)):
        c.label((cx, cy + dy), f"\\mathrm{{{f}}}", color=col, gap=0, pos="center")
    c.text((cx, 2.1), "a drop", pos="above", tick=True)

    def at(p):
        return 0.4 * (p - 3)
    sx = 4.0
    c.path([(sx, 0), (sx + 0.14, 0), (sx + 0.14, 2.0), (sx, 2.0)], closed=True, width=0.8, fill="white")
    c.path([(sx, at(4.2)), (sx + 0.14, at(4.2)), (sx + 0.14, at(4.4)), (sx, at(4.4))], closed=True, color=None, fill=ACID)
    for k in range(3, 9):
        c.segment((sx - 0.05, at(k)), (sx, at(k)), width=0.7)
        c.label((sx - 0.05, at(k)), str(k), pos="left", gap=3, tick=True)
    c.text((sx + 0.07, 2.1), "pH", pos="above", tick=True)
    for v, words, col in ((7, "pure water", "ink"), (RAIN, "normal rain", PROTON), (4.3, "acid rain", ACID)):
        if v != 4.3:
            c.segment((sx, at(v)), (sx + 0.14, at(v)), color=col, width=2.0)
        c.text((sx + 0.18, at(v)), words, pos="right", color=col, tick=True, gap=2)
