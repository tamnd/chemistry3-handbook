"""P2, Chapter 5, fig:far-summary. The settled brown gas: two tubes, two rates, one valley."""

from _p2_05 import BACKWARD, BOTTOM, NO2, PAIR, SHAPES, TUBES, shade, tube, valley

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("p2-05-summary-three-views", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of the brown gas. What you see: a pale tube from the ice and a dark tube from hot water, both with an arrow "
            "to one light brown tube. What the particles do: one pair N2O4 and two single molecules NO2, with an arrow in each "
            "direction and the words equally often. What the symbols say: a curve of the Gibbs energy with a ball at its lowest "
            "point, and K is e to the minus Delta G over RT.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    for x, i, word in ((1.4, 0, "0 °C"), (5.0, 1, "25 °C"), (8.6, 2, "50 °C")):
        tube(see, x, 2.2, 1.7, 6.6, shade(TUBES[i][1]), tip=0.9)
        see.text((x, 1.3), word, pos="center")
    see.arrow((2.6, 5.0), (3.8, 5.0), color="muted", width=1.4)
    see.arrow((7.4, 5.0), (6.2, 5.0), color="muted", width=1.4)

    ch.molecule(do, (2.4, 6.0), "N2O4", r=0.62, shapes=SHAPES)
    ch.molecule(do, (7.7, 7.2), "NO2", r=0.62, turn=20)
    ch.molecule(do, (7.7, 4.6), "NO2", r=0.62, turn=200)
    do.arrow((4.2, 6.35), (6.0, 6.35), color="accent", width=1.6)
    do.arrow((6.0, 5.65), (4.2, 5.65), color=BACKWARD, width=1.6)
    do.text((5.0, 2.4), "both ways equally often", pos="center")
    do.text((2.4, 3.6), "no colour", pos="center", color=PAIR)
    do.text((7.7, 3.3), "brown", pos="center", color=NO2)

    def spot(a):
        return 1.2 + 7.6 * a, 5.6 + 0.75 * valley(4.73, (1, 0), (-1, 2), a)

    symbols.curve([spot(i / 200) for i in range(201)], color="accent")
    x, y = spot(BOTTOM)
    symbols.circle((x, y + 0.33), 0.30, color="ink", fill="ink")
    symbols.arrow((1.0, 3.9), (1.0, 9.3), color="ink", width=0.8)
    symbols.label((1.0, 9.3), "G", pos="right")
    symbols.arrow((1.0, 3.9), (9.4, 3.9), color="ink", width=0.8)
    symbols.text((1.2, 3.75), "$\\mathrm{N_2O_4}$", pos="below", gap=2)
    symbols.text((8.6, 3.75), "$2\\,\\mathrm{NO_2}$", pos="below", gap=2)
    symbols.label((5.0, 1.4), r"K = \mathrm{e}^{-\Delta G^\circ/RT} = 0.148", pos="center")
