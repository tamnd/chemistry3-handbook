"""E1, How to use this book, fig:e1-three-views-key. Soap in hard water as you see it, as particles and as symbols."""

from _e1 import METAL, MINUS, ion, surfactant, water
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch

FLAKE = "#8B8F98"


@figure("e1-00-three-views-key", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of soap in hard water. What you see: a basin with water and grey flakes that swim on it. What the particles do: one calcium ion between the minus heads "
            "of two soap ions, whose tails point away. What the symbols say: one calcium ion and two soap ions give one solid.")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(1.25, 5.2), (8.75, 5.2), (8.2, 2.7), (7.0, 1.9), (3.0, 1.9), (1.8, 2.7)], closed=True, color=None, fill=tint("#0284C7", 0.75), layer=FILL)
    see.path([(0.8, 6.6), (1.8, 2.7), (3.0, 1.9), (7.0, 1.9), (8.2, 2.7), (9.2, 6.6)], color="ink", width=1.5)
    for x, y, s in ((2.3, 5.2, 0.5), (3.6, 5.25, 0.7), (5.2, 5.2, 0.45), (6.5, 5.25, 0.75), (7.9, 5.2, 0.4), (4.4, 4.2, 0.3), (6.0, 3.7, 0.35), (3.0, 3.6, 0.3)):
        see.polygon([(x - s, y), (x - 0.4 * s, y + 0.45 * s), (x + 0.5 * s, y + 0.35 * s), (x + s, y - 0.1 * s), (x + 0.3 * s, y - 0.4 * s), (x - 0.6 * s, y - 0.35 * s)],
                    color="#4B5563", width=0.6, fill=FLAKE)
    see.text((5, 7.7), STRUT + "grey flakes")
    water(do, 0, 0, 10, 9, skin=False)
    surfactant(do, (5, 6.0), 90, length=2.5, r=0.55, corners=12, swing=0.16, bend=8)
    surfactant(do, (5, 3.0), 270, length=2.5, r=0.55, corners=12, swing=0.16, bend=-8)
    ion(do, (5, 4.5), r"\mathrm{Ca^{2+}}", 0.85)
    do.text((5.85, 7.4), STRUT + "tail", pos="right", gap=0)
    do.text((5.85, 6.0), STRUT + "head", pos="right", gap=0, color=MINUS)
    do.text((6.1, 4.5), STRUT + "calcium", pos="right", gap=0, color=METAL)
    for y, t, colour in ((7.4, r"\mathrm{Ca^{2+}}", METAL), (6.3, "+", "ink"), (5.2, r"\mathrm{2\,C_{17}H_{35}COO^-}", MINUS), (2.4, r"\mathrm{Ca(C_{17}H_{35}COO)_2}", "ink")):
        symbols.label((5, y), t, pos="center", color=colour)
    symbols.arrow((5, 4.5), (5, 3.2), width=1.1)
    symbols.text((5, 1.3), STRUT + "a solid", color="mutedtext")
