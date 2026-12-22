"""F4, Chapter 1, fig:nam-three-views. Baking soda in three views: 8 sodium ions and 8 hydrogencarbonate ions."""

from _f4_names import carbonate, heap

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"


@figure("f4-01-three-views-baking-soda", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of baking soda. What you see: a heap of white powder. What the particles do: eight sodium ions and eight "
            "hydrogencarbonate ions stand in rows by turns. What the symbols say: NaHCO3, with one sodium ion for each "
            "hydrogencarbonate ion.")
def three_views_baking_soda(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(0.7, 3.4), (1.5, 2.5), (8.5, 2.5), (9.3, 3.4)], width=1.2)
    heap(see, 5, 2.9, 6.8, 3.4, grains=15)
    see.text((5, 1.2), "a white powder", pos="center", color="muted")
    n = [0, 0]
    for i in range(4):
        for j in range(4):
            x, y = 1.4 + 2.4 * i, 1.15 + 2.35 * j
            if (i + j) % 2:
                el.atom(do, (x, y), "Na", r=0.72, charge=1, size="scriptsize")
            else:
                carbonate(do, x - 0.1, y, hydrogen=True)
            n[(i + j) % 2] += 1
    assert n == [8, 8]
    symbols.label((5, 7.4), ch.tex("NaHCO3", "s"), pos="center")
    symbols.label((5, 5.2), r"\mathrm{Na^+}\ \text{and}\ \mathrm{HCO_3^-}", pos="center")
    symbols.text((5, 3.7), "one to one", pos="center")
    symbols.text((5, 1.9), "no name is in it", pos="center", color="muted")
