"""T3, Chapter 1, fig:www-map-of-the-canal. The ditch between two streets, the school, the creek and the river."""

from _t3 import BACK, GONE, GREY, WATER, arrow, page, tint, words
from _t3_01 import rect
from chb.figlib import WIDE, figure


@figure("t3-01-map-of-the-canal", size=(WIDE, 3.55), kind="map",
        alt="A map. A long ochre strip, the ditch, runs from north to south between two streets with houses on both sides. The "
            "school stands at the middle of the strip. A creek runs to the north of it and a wide river to the south. A scale shows"
            " 200 metres. An arrow points to the north.")
def views(c):
    page(c, WIDE, 3.55)
    rect(c, 0.2, 0.25, 10.6, 8.75, GREY, "#EFE9DC", 0.35, 0.8, layer=BACK)
    c.polygon([(0.2, 0.25), (10.6, 0.25), (10.6, 1.25), (7.0, 1.45), (3.6, 1.2), (0.2, 1.4)], fill=tint(WATER, 0.62), color=WATER, width=0.8)
    words(c, 2.0, 0.8, "river", colour=WATER)
    c.path([(0.2, 8.05), (2.6, 7.95), (4.6, 8.25), (7.2, 8.0), (10.6, 8.3)], color=WATER, width=2.6, smooth=True)
    words(c, 9.4, 7.8, "creek", colour=WATER)
    long, y0 = 5.28, 2.35
    k = long / 9.8                        # centimetres for 100 m: the filled part is 3200 feet long
    y1 = y0 + long
    rect(c, 5.2, y0, 5.55, y1, GONE, GONE, 0.55)
    for x, name in ((4.35, "97th Street"), (6.4, "99th Street")):
        rect(c, x - 0.09, y0 - 0.3, x + 0.09, y1 + 0.2, None, GREY, 0.45, 0)
        words(c, x + (-1.75 if x < 5 else 1.75), y1 - 0.15, name, colour=GREY)
    for i in range(19):
        y = y0 + 0.02 + long * i / 19
        for x in (4.02, 4.56, 6.02, 6.6):
            if x in (4.56, 6.02) and abs(y - (y0 + long / 2)) < 0.75:
                continue
            if (x == 4.02 and abs(y - 4.95) < 0.2) or (x > 6 and abs(y - 3.22) < 0.2):
                continue
            rect(c, x, y, x + 0.16, y + 0.16, "ink", GREY, 0.5, 0.6)
    rect(c, 4.72, y0 + long / 2 - 0.28, 5.12, y0 + long / 2 + 0.38, "ink", "#C8A46B", 0.4, 1.0)
    c.segment((4.7, y0 + long / 2 + 0.05), (3.0, y0 + long / 2 + 0.05), color=GREY, width=0.7)
    words(c, 2.95, y0 + long / 2 + 0.05, "school", pos="left")
    c.segment((5.57, 3.3), (7.75, 3.3), color=GREY, width=0.7)
    words(c, 7.8, 3.3, ["the filled ditch,", "about 1 km long"], pos="right", colour=GONE)
    arrow(c, [(9.7, 5.0), (9.7, 6.1)], colour="ink")
    words(c, 9.7, 6.35, "north")
    c.segment((8.4, 1.9), (8.4 + 2 * k, 1.9), color="ink", width=1.6)
    for x in (8.4, 8.4 + 2 * k):
        c.segment((x, 1.82), (x, 1.98), color="ink", width=1.0)
    words(c, 8.4 + k, 2.2, "200 m")
