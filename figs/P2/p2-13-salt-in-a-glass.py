"""P2, Chapter 13, fig:sea-salt-in-a-glass. The nine grams of salt from one glass, sorted by ion."""

from _p2_13 import BICARB, BORATE, CARB, PLUS, SHELL, table, tumbler

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
W = {r["solute"]: float(r["mass_fraction"]) for r in table("sea-water-reference", "composition.csv")}
GRAMS = 0.250 * 1.025 * 35.165                         # g of salt in 250 mL
SIX = ("Cl-", "Na+", "SO4^2-", "Mg^2+", "Ca^2+", "K+")
MASS = {n: GRAMS * W[n] for n in SIX}
REST = GRAMS - sum(MASS.values())
assert round(GRAMS, 1) == 9.0 and round(100 * REST / GRAMS, 1) == 0.6 and round(REST * 1000) == 57
assert [round(MASS[n], 2) for n in SIX] == [4.96, 2.76, 0.70, 0.33, 0.11, 0.10]
FILLS = {"Cl-": BICARB, "Na+": PLUS, "SO4^2-": CARB, "Mg^2+": BORATE, "Ca^2+": SHELL, "K+": "#6B7280"}


@figure("p2-13-salt-in-a-glass", size=(FULL, 2.2), kind="drawing",
        alt="Left: a full glass of sea water. An arrow leads to an empty glass with a heap of white salt beside it, 9.0 g. "
            "Right: a bar of these 9 grams, cut in proportion: chloride 4.96, sodium 2.76, sulfate 0.70, magnesium 0.33, "
            "calcium 0.11 and potassium 0.10 g. A thin line at the end, 0.06 g, is all the rest.")
def salt_in_a_glass(c):
    tumbler(c, 0.9, 0, w=1.6, h=2.9, level=0.85)
    c.arrow((2.0, 1.3), (3.0, 1.3), width=1.2)
    c.text((2.5, 1.6), "dry", pos="center")
    c.path([(3.3, 0.02), (6.1, 0.02)], color="muted", width=1.4)
    c.path([(3.6, 0.05), (4.0, 0.42), (4.45, 0.78), (4.75, 0.84), (5.05, 0.72), (5.5, 0.36), (5.8, 0.05)], closed=True,
           color="ink", width=0.8, fill=tint("ink", 0.94))
    c.text((4.7, -0.35), "9.0 g of salt", pos="center")
    c.text((0.9, -0.35), "250 mL", pos="center")
    x0, wide, y0, y1, at = 6.9, 7.4, 1.0, 1.9, 0.0
    for n in SIX:
        a, b = x0 + wide * at, x0 + wide * (at + MASS[n] / GRAMS)
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color="ink", width=0.4, fill=tint(FILLS[n], 0.5))
        at += MASS[n] / GRAMS
        mid = (a + b) / 2
        if MASS[n] > 0.5:
            c.label((mid, (y0 + y1) / 2 if MASS[n] > 1 else y1 + 0.28), ch.tex(n), pos="center" if MASS[n] > 1 else "left", gap=0)
            c.text((mid, y0 - 0.25), f"{MASS[n]:.2f} g", pos="center")
        else:
            k = ("Mg^2+", "Ca^2+", "K+").index(n)
            up = (mid - 0.55 + 0.35 * k, y1 + 0.75 + 0.42 * k)
            c.segment((mid, y1), (mid, up[1]), color="muted", width=0.5)
            c.label((mid + 0.04, up[1]), ch.tex(n) + f"\\ {MASS[n]:.2f}\\,\\mathrm{{g}}", pos="left" if k < 2 else "above", gap=2)
    a = x0 + wide * at
    c.path([(a, y0), (x0 + wide, y0), (x0 + wide, y1), (a, y1)], closed=True, color=None, fill="ink")
    c.text((x0 + wide - 0.05, y0 - 0.65), "all the rest, 0.06 g", pos="left", gap=0)
    c.segment((x0 + wide - 0.02, y0), (x0 + wide - 0.02, y0 - 0.65), color="muted", width=0.5)
