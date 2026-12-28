"""T6, Chapter 11, opening. A bed of grains in three views."""

# names
from _t6 import A, LINE, curve, mol, page, panel, plot, soft, words
from _t6_09 import CLAY
from _t6_11 import GAS, bed, grain

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-11-three-views-bed", size=(FULL, H), kind="three-views",
        alt="Three views of a bed of grains. What you see: a glass jar full of round grains. What the molecules do: violet A winds through the gaps between the grains, and some of it goes into a grain. What the symbols say: the loss of pressure of a metre of bed grows when the width of the grain falls, and the working share grows, too.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    bed(c, 1.05, 2.0, 3.45, 5.7, 0.2)
    c.path([(1.05, 6.2), (1.05, 1.85), (1.2, 1.7), (3.3, 1.7), (3.45, 1.85), (3.45, 6.2)], color=LINE, width=2.0)
    words(c, 2.25, 0.85, ["A jar full of grains.", "Four tenths of it is air."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    for x, y in ((5.5, 5.55), (7.15, 5.75), (8.2, 4.6), (6.35, 4.2), (5.2, 3.6), (7.5, 3.1), (6.1, 2.55)):
        grain(c, x, y, 0.68, share=0.6)
    road = soft([(6.3, 6.6), (6.35, 5.2), (7.15, 4.75), (7.2, 4.1), (6.7, 3.3), (6.85, 2.4), (6.95, 1.7)])
    c.path(road, color=GAS, width=1.6, arrow="->")
    for x, y in ((6.33, 5.9), (6.45, 5.12), (7.2, 4.5), (6.95, 3.62), (6.78, 2.6), (6.75, 6.2)):
        mol(c, x, y, "A", 0.09)
    c.path([(7.0, 4.75), (7.12, 5.2)], color=A, width=1.4, arrow="->")
    mol(c, 7.15, 5.5, "A", 0.09)
    mol(c, 7.4, 5.95, "B", 0.09)
    words(c, 6.75, 0.85, ["A finds its way through gaps.", "Some of it goes inside."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    at = plot(c, (9.75, 2.9, 12.7, 5.7), (0, 1), (0, 1), (), ())
    curve(c, at, lambda u: 0.08 + 0.09 / (u + 0.1), 0.0, 1, colour=GAS)
    curve(c, at, lambda u: 0.1 / (u + 0.13) - 0.03, 0.0, 1, colour=CLAY)
    words(c, *at(0.42, 0.42), r"$\Delta p/L$", pos="right", colour=GAS)
    c.segment(at(0.40, 0.38), at(0.30, 0.30), color=GAS, width=0.8)
    words(c, *at(0.6, 0.70), r"$\eta_\mathrm{eff}$", colour=CLAY)
    c.segment(at(0.5, 0.66), at(0.05, 0.53), color=CLAY, width=0.8)
    words(c, 11.2, 2.45, "width of the grain", colour="mutedtext")
    words(c, 11.2, 0.85, ["Small grains work well", "and cost much pressure."])
