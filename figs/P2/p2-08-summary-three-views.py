"""P2, Chapter 8, fig:pro-summary-three-views. The chapter in three views: the cup, the crowd, and the two numbers."""

from _p2_08 import CABBAGE, PROTON, juice, ph, places, weak_h

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

GREY = "#C9CED6"
SHOW = 24                                              # whole molecules in the box; in the vinegar it is 218 for one ion
assert round(ph(weak_h(0.83)), 2) == 2.42


@figure("p2-08-summary-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of vinegar. What you see: a cup of red cabbage juice. What the particles do: a crowd of whole acid "
            "molecules with one oxonium ion and one minus ion among them. What the symbols say: the acid constant, pKa 4.76, "
            "a concentration of 0.83 and a pH of 2.42.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    juice(see, 2.9, 3.2, 3.8, 3.8, CABBAGE["red"])
    see.text((4.8, 2.2), "vinegar in the juice")
    c = do
    c.path([(0.5, 1.2), (9.5, 1.2), (9.5, 8.3), (0.5, 8.3)], closed=True, width=0.9, fill="#F7F9FB")
    for k, (x, y) in enumerate(places(SHOW + 2, (1.1, 1.8, 8.9, 7.7), 1.15, seed=3)):
        if k < SHOW:
            c.circle((x - 0.1, y), 0.36, n=30, fill=GREY, width=0.5)
            c.circle((x + 0.34, y), 0.19, n=20, fill=tint(PROTON, 0.25), width=0.5)
        else:
            c.circle((x, y), 0.36, n=30, fill=GREY if k == SHOW else tint(PROTON, 0.25), width=0.9)
            c.segment((x - 0.18, y), (x + 0.18, y), width=1.1)
            if k > SHOW:
                c.segment((x, y - 0.18), (x, y + 0.18), width=1.1)
    symbols.label((5, 7.6), "K_\\mathrm{a} = \\frac{\\mathrm{[H_3O^+][A^-]}}{\\mathrm{[HA]}}", pos="center")
    symbols.label((5, 5.3), "\\mathrm{p}K_\\mathrm{a} = 4.76", pos="center")
    symbols.label((5, 3.9), "c = 0.83\\ \\mathrm{mol/L}", pos="center")
    symbols.label((5, 2.2), "\\mathrm{pH} = 2.42", pos="center")
