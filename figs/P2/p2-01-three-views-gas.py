"""P2, Chapter 1, fig:eqp-three-views-gas. The glass, its particles, and the equation as an account in grams."""

from _p2_01 import GRAMS, LEFT, RIGHT, WATER, Larger, reading, scale, tumbler

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel

ALT = ("Three panels. What you see: a foaming glass on a scale. What the particles do: hydrogen ions and "
       "hydrogencarbonate ions in the water, and carbon dioxide molecules that rise. What the symbols say: 3 NaHCO3 "
       "10.00 g and C6H8O7 7.62 g make 17.62 g; 3 CO2 5.24 g, 3 H2O 2.14 g and Na3C6H5O7 10.24 g make 17.62 g.")
O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]}


@figure("p2-01-three-views-gas", size=(FULL, 2.3), panels=3, alt=ALT, kind="three-views")
def three_views_gas(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    big = Larger(see, 2.6, (5, 0.5))
    pan = scale(big, 0, 0, f"{reading(10):.1f} g")
    tumbler(big, 0, pan, w=1.7, foam=0.4, bubbles=22, seed=4)

    ch.fill(do, Vessel((0.3, 0.3, 9.7, 5.8)), {"H+": 3, "HCO3-": 3}, r=0.52, seed=6, shapes=SHAPES, gap=0.3)
    ch.fill(do, Vessel((0.3, 6.1, 9.7, 9.4)), {"CO2": 3}, r=0.52, seed=2, gap=0.3)
    do.path([(0, 0), (10, 0), (10, 5.95), (0, 5.95)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    do.segment((0, 5.95), (10, 5.95), color=WATER, width=0.6)

    def row(y, words, grams):
        symbols.label((0.35, y), words, pos="right", gap=0)
        symbols.text((9.7, y), grams, pos="left", gap=0)
    y = 8.6
    for side in (LEFT, RIGHT):
        for s, n in side.items():
            row(y, ch.terms({s: n}), f"{GRAMS[s]:.2f} g")
            y -= 1.1
        symbols.segment((6.0, y + 0.5), (9.7, y + 0.5), width=0.6)
        row(y, "\\mathrm{sum}", f"{sum(GRAMS[s] for s in side):.2f} g")
        y -= 1.5
    assert round(sum(GRAMS[s] for s in LEFT), 2) == round(sum(GRAMS[s] for s in RIGHT), 2) == 17.62
