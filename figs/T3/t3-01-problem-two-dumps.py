"""T3, Chapter 1, fig:www-problem-two-dumps. The same pit in clay and in sand, with a cellar 20 m away."""

from _t3 import BACK, GREY, WATER, arrow, page, tint, words
from _t3_01 import EARTH, drum, house, rect, tub
from chb.figlib import FULL, figure


@figure("t3-01-problem-two-dumps", size=(FULL, 2.7), kind="drawing",
        alt="Two cuts through the ground, one above the other in columns. Left, a pit with drums in clay, and a short arrow of 0.05"
            " m in a year. Right, the same pit in sand, and a long arrow of 50 m in a year that passes the house. In both a house "
            "with a cellar stands 20 m from the pit.")
def views(c):
    page(c, FULL, 2.7)
    g = 4.4
    for x, name, speed, ink in ((0.2, "clay", "0.05 m in a year", "#8A7F78"), (6.85, "sand", "50 m in a year", "#C8A46B")):
        rect(c, x, 0.9, x + 6.3, g, None, ink, 0.62, 0, layer=BACK)
        pit = tub(x + 0.4, x + 2.2, g, 1.7, 0.3)
        c.polygon(pit, fill=tint(EARTH, 0.6), color=EARTH, width=1.2)
        for i in range(3):
            drum(c, x + 0.78 + 0.36 * i, g - 1.65, 0.28, 0.38)
        house(c, x + 5.0, g, 1.0, 0.7, cellar=1.1)
        c.arrow((x + 2.3, g + 0.35), (x + 4.95, g + 0.35), color=GREY, width=0.8, both=True)
        words(c, x + 3.6, g + 0.7, "20 m", colour=GREY)
        y = g - 1.45
        if name == "clay":
            arrow(c, [(x + 2.05, y), (x + 2.4, y)], colour=WATER, width=1.6)
        else:
            arrow(c, [(x + 2.05, y), (x + 6.25, y)], colour=WATER, width=1.6)
        words(c, x + 2.75 if name == "clay" else x + 2.3, y + (0 if name == "clay" else 0.4), speed, pos="right", colour=WATER)
        words(c, x + 0.6, 1.2, name)
