"""T2, Chapter 11, fig:scd-lab-wet-sand. The set-up of lab:scd-wet-sand: two flat bowls on slips of paper, S and W, the scale, the
thermometer, the spoon and the glasses."""

from _t2 import BACK, GREY, MOLECULES, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import SAND, steam
from chb.figlib import FULL, figure


@figure("t2-11-lab-wet-sand", size=(FULL, 2.7), kind="drawing",
        alt="Two flat bowls stand on a table, each on a slip of paper. The one with the letter S holds dark sand, the one with W "
            "holds water. Beside them lie a pocket scale, a thermometer, a spoon and safety glasses.")
def views(c):
    page(c, FULL, 2.7)
    c.segment((0.3, 1.5), (13.1, 1.5), color="ink", width=1.4)
    for x, t, ink, name in ((2.2, "S", SAND, "50 g of sand and 12 g of water"), (6.2, "W", WATER, "25 g of water")):
        rect(c, x - 1.4, 1.53, x + 1.4, 1.62, colour=GREY, width=0.7)
        c.path([(x - 1.35, 2.75), (x - 1.0, 1.7), (x + 1.0, 1.7), (x + 1.35, 2.75)], color="ink", width=1.5)
        c.polygon([(x - 1.16, 2.18), (x - 1.0, 1.72), (x + 1.0, 1.72), (x + 1.16, 2.18)], fill=tint(ink, 0.3 if t == "S" else 0.6), color=ink, width=0.7, layer=BACK)
        words(c, x, 1.05, f"lab {t}")
        steam(c, x, 2.9, h=0.8, n=3, gap=0.6)
    words(c, 2.2, 4.6, ["50 g of sand", "12 g of water"], colour=SAND)
    words(c, 6.2, 4.6, "25 g of water", colour=WATER)
    x = 9.6
    rect(c, x - 0.9, 1.53, x + 0.9, 2.0, colour="ink", fill=GREY, k=0.6, width=1.2)
    rect(c, x - 0.75, 2.0, x + 0.75, 2.12, colour="ink", fill=GREY, k=0.85, width=1.0)
    rect(c, x - 0.45, 1.63, x + 0.45, 1.9, colour="ink", fill=MOLECULES, k=0.85, width=0.7)
    words(c, x, 1.05, "scale")
    words(c, x, 3.0, ["only for", "a reading"], colour="mutedtext")
    x = 12.1
    rect(c, x - 0.45, 1.53, x + 0.45, 2.7, colour="ink", fill=GREY, k=0.8, width=1.2)
    words(c, x, 2.1, "21 °C")
    words(c, x, 1.05, "room")
    c.path([(9.3, 5.2), (10.4, 5.2)], color="ink", width=1.6)
    for s in (9.55, 10.75):
        c.rounded_rect(s - 0.5, 4.75, s + 0.5, 5.5, 0.2, color="ink", width=1.4, fill=tint(WATER, 0.9))
    words(c, 10.15, 5.9, "safety glasses")
    words(c, 4.2, 0.4, "the bowls stay on the table all day", colour="mutedtext")
