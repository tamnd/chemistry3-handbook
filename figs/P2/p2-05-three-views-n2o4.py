"""P2, Chapter 5, fig:far-three-views-n2o4. The brown tube at 25 °C in three views: 13 pairs, 6 single molecules."""

from _p2_05 import NO2, PAIR, SHAPES, TUBES, shade, tube

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

PAIRS, SPLITS = 13, 3
assert round(SPLITS / (PAIRS + SPLITS), 2) == 0.19 == round(TUBES[1][2], 2)


@figure("p2-05-three-views-n2o4", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of the tube at 25 degrees Celsius. What you see: a sealed tube with a light brown gas. What the "
            "particles do: 13 pairs N2O4 and 6 single molecules NO2 in one box. What the symbols say: N2O4 and 2 NO2 with an "
            "arrow in each direction.")
def three_views_n2o4(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    tube(see, 5, 0.6, 2.2, 9.0, shade(TUBES[1][1]), tip=1.1)
    ch.fill(do, ch.Vessel((0.3, 0.3, 9.7, 9.7)), {"N2O4": PAIRS, "NO2": 2 * SPLITS}, r=0.34, seed=12, shapes=SHAPES, gap=0.08)
    do.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, color="muted", width=0.6)
    symbols.label((5, 6.6), r"\mathrm{N_2O_4(g)} \rightleftharpoons \mathrm{2\,NO_2(g)}", pos="center")
    symbols.text((2.3, 5.2), "no colour", color=PAIR)
    symbols.text((7.6, 5.2), "brown", color=NO2)
    symbols.text((5, 3.2), "13 whole, 3 split", color="muted")
    symbols.text((5, 2.1), "of each 16", color="muted")
