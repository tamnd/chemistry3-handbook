"""E1, Chapter 7, fig:bak-cake-in-three-views. A cake: what you see, what the particles do, what the symbols say."""

from _e1_07 import DOUGH, SHAPES, Vessel, slice_of_cake

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

BLUE = "#0284C7"


@figure("e1-07-cake-in-three-views", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three panels. What you see: a slice of cake with many holes in the crumb. What the particles do: hydrogen ions, hydrogencarbonate ions and sodium ions in "
            "wet batter, and carbon dioxide molecules in a bubble. What the symbols say: HCO3 minus and H plus give H2O and CO2, and 5 g give 1.46 L.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    slice_of_cake(see, 1.0, 2.0, 8.0, 6.2, crumb=DOUGH, n=130, r=(0.1, 0.42), seed=3)
    see.segment((0.3, 1.9), (9.7, 1.9), color="muted", width=1.4)

    do.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, color=None, fill=tint(BLUE, 0.86), layer=BACK)
    do.circle((6.3, 6.3), 3.1, color="muted", width=0.9, fill="white", layer=BACK)
    for p, turn in (((5.2, 7.7), 20), ((7.6, 7.2), 100), ((5.0, 5.4), 150), ((7.4, 4.9), 60)):
        ch.molecule(do, p, "CO2", r=0.46, turn=turn)
    ch.fill(do, Vessel((0.2, 0.2, 9.8, 2.9)), {"HCO3-": 2, "H+": 2, "Na+": 2}, r=0.46, seed=9, shapes=SHAPES, gap=0.25)
    ch.molecule(do, (1.6, 8.3), "HCO3-", r=0.46, turn=30, shapes=SHAPES)
    ch.molecule(do, (1.4, 5.2), "H+", r=0.46)
    do.text((8.6, 9.45), "bubble", size="footnotesize")
    do.segment((8.3, 9.1), (7.8, 8.8), width=0.6)

    s = symbols
    for y, t in ((8.2, ch.tex("HCO3-") + "+" + ch.tex("H+")), (5.5, ch.tex("H2O") + "+" + ch.tex("CO2"))):
        s.label((5, y), t, pos="center", size="large")
    s.arrow((5, 7.5), (5, 6.25), width=1.2)
    s.segment((0.8, 4.2), (9.2, 4.2), color="light", width=0.8)
    s.text((5, 3.2), "5 g of baking soda")
    s.arrow((5, 2.55), (5, 1.75), width=1.0)
    s.text((5, 1.0), "1.46 L of gas")
