"""P1, Chapter 1, fig:ato-definite-proportions. Black oxide from 100 parts of green copper carbonate, three times."""

from _p1_01 import ATOM, COPPER

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
MADE = 100 * 125 / 180                   # Proust 1799: 180 pounds of his own carbonate leave 125 of oxide
MINED = 100 * 69 / 99                    # 69 grains from 99, for the malachite of Aragon, after his correction
CUO = ATOM["Cu"] + ATOM["O"]
TODAY = 100 * 2 * CUO / (2 * CUO + 12.011 + 2 * ATOM["O"] + 2 * 1.008 + ATOM["O"])
assert [f"{v:.1f}" for v in (MADE, MINED, TODAY)] == ["69.4", "69.7", "71.9"]


@figure("p1-01-definite-proportions", size=(FULL, 1.75), kind="graph",
        alt="Three bars of equal length, each 100 parts of green copper carbonate. The part that stays as black oxide is "
            "69.4 for a powder that Proust made in a glass, 69.7 for malachite from a mine, and 71.9 from the formula of "
            "today. The rest is gas and water.")
def definite(c):
    u = 0.098
    for y, v, words in ((2.7, MADE, "made in a glass, 1799"), (1.5, MINED, "from a mine, 1799"), (0.3, TODAY, "formula of today")):
        c.path([(0, y), (v * u, y), (v * u, y + 0.8), (0, y + 0.8)], closed=True, fill=tint("ink", 0.35), width=0.7)
        c.path([(v * u, y), (100 * u, y), (100 * u, y + 0.8), (v * u, y + 0.8)], closed=True, fill=tint("#2E8B57", 0.6), width=0.7)
        c.text((v * u / 2, y + 0.4), f"{v:.1f}", color="white")
        c.text((-0.25, y + 0.4), words, pos="left")
    c.text((35 * u, 4.0), "black oxide that stays")
    c.text((86 * u, 4.0), "gas and water")
