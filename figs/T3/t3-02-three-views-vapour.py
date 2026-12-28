"""T3, Chapter 2, fig:hzx-three-views-vapour. An open dish seen, as particles, and as two numbers."""

from _t3 import BACK, GREY, WATER, arrow, page, tint, words
from _t3_02 import rect, specks, table
from chb.figlib import FULL, figure


@figure("t3-02-three-views-vapour", size=(FULL, 2.6), kind="three-views",
        alt="Three pictures. Left, what you see: a flat dish with a clear liquid on a table. In the middle, the particles: many "
            "close together in the liquid, a few in the air, with three arrows up and two arrows down. Right, the symbols: 10 "
            "milligrams in a cubic metre are there, 25 may be there, and 10 divided by 25 is 0.4.")
def views(c):
    page(c, FULL, 2.6)
    for x, t in ((2.2, "what you see"), (6.73, "the particles"), (11.3, "the symbols")):
        words(c, x, 6.15, t, colour=GREY)
    for x in (4.45, 9.05):
        c.segment((x, 0.5), (x, 6.2), color="light", width=0.8)
    table(c, 0.6, 3.8, 1.9, 1.2)
    c.path([(1.0, 2.5), (1.15, 1.95), (3.25, 1.95), (3.4, 2.5)], color="ink", width=1.4)
    c.polygon([(1.09, 2.2), (1.15, 1.97), (3.25, 1.97), (3.31, 2.2)], fill=tint(WATER, 0.6), color=WATER, width=0.8, layer=BACK)
    words(c, 2.2, 3.4, "nothing happens")
    rect(c, 4.9, 0.7, 8.6, 2.3, None, WATER, 0.85, 0, layer=BACK)
    c.segment((4.9, 2.3), (8.6, 2.3), color=WATER, width=1.0)
    specks(c, 5.0, 0.8, 8.5, 2.18, 95, 4, r=0.085, apart=2.1)
    specks(c, 5.0, 2.6, 8.5, 5.6, 11, 9, r=0.085, apart=6, keep=lambda x, y: min(abs(x - a) for a in (5.4, 6.1, 6.8, 7.5, 8.2)) > 0.17 or y > 4.0)
    for x in (5.4, 6.8, 8.2):
        arrow(c, [(x, 2.5), (x, 3.7)])
    for x in (6.1, 7.5):
        arrow(c, [(x, 3.7), (x, 2.5)])
    words(c, 11.3, 5.0, ["what is there", "$10\\ \\mathrm{mg/m^3}$"], line=0.55)
    words(c, 11.3, 3.4, ["what may be there", "$25\\ \\mathrm{mg/m^3}$"], line=0.55)
    words(c, 11.3, 1.6, "$\\mathrm{HQ} = \\frac{10}{25} = 0.4$")
