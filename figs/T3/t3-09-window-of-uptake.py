"""T3, Chapter 9, fig:dlt-window-of-uptake. A pale window in the plane of fat-loving against size, where a molecule is taken up."""

from _t3 import GREY, tint, words
from _t3_09 import ASK, SMALL, Paper, bead
from chb.figlib import FILL, figure


@figure("t3-09-window-of-uptake", size=(5.3, 3.3), kind="graph",
        alt="A graph. The across axis is how fat-loving the molecule is, the ratio K ow on a scale of powers of ten from 0.01 to a "
            "million. The up axis is the size "
            "of the molecule, from small to about 1200 daltons. A pale rounded window sits in the lower middle: inside it uptake is "
            "good. Three regions outside are named: too fond of water on the left, too fond of fat on the right, too large along "
            "the top. Three dots sit inside the window and three outside it.",
        aspect="auto")
def window(c):
    p = Paper(c, (1.9, 12.6), (1.5, 7.4), (-2, 6), (0, 1300))
    # the window: a rounded band in the middle-low, drawn
    poly = [(-0.5, 60), (0.0, 520), (1.0, 820), (2.5, 900), (3.8, 760), (4.3, 420), (4.0, 60)]
    c.polygon([p.at(u, v) for u, v in poly], fill=tint(SMALL, 0.85), color=ASK, width=1.2, layer=FILL)
    words(c, *p.at(1.9, 420), "uptake is good", colour=ASK)
    p.bottom([-2, 0, 2, 4, 6], "how fat-loving: $K_\\mathrm{ow}$",
             names=["0.01", "1", "100", "10{,}000", "$10^6$"])
    p.left([0, 500, 1000], "size, daltons")
    # names of the outside regions
    words(c, *p.at(-1.1, 900), ["too fond", "of water"], colour=GREY, pos="center")
    words(c, *p.at(5.2, 500), "too fond of fat", colour=GREY, pos="center")
    words(c, *p.at(1.1, 1150), "too large", colour=GREY)
    for u, v in [(0.5, 300), (1.6, 250), (2.6, 500)]:
        bead(c, *p.at(u, v))
    for u, v in [(-1.5, 400), (5.0, 300), (2.0, 1150)]:
        bead(c, *p.at(u, v), colour=GREY, ring=True)
