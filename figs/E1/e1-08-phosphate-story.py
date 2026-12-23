"""E1, Chapter 8, fig:lau-phosphate. Three dates of phosphorus in laundry powder in Europe, and a lake with much and with little of it."""

import random

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import BACK, FILL, FULL, figure

DATES = ((1.9, "2003", "the makers of phosphate:", "others bring more"), (6.7, "March 2012", "the European Union", "passes the law"),
         (11.3, "30 June 2013", "less than 0.5 g of", "phosphorus in a dose"))


@figure("e1-08-phosphate-story", size=(FULL, 2.7), kind="map",
        alt="A time line: in 2003 the makers of phosphate say that others bring more phosphorus, in March 2012 the European Union passes a law, and from 30 June "
            "2013 a dose has less than half a gram of phosphorus. Below, two lakes: with a lot of phosphorus full of algae and with a dead fish at the bottom, and with little.")
def story(c):
    page(c, FULL, 2.7)
    c.arrow((0.3, 5.1), (13.3, 5.1), color="muted", width=1.2)
    for x, date, a, b in DATES:
        c.circle((x, 5.1), 0.1, color="ink", fill="ink")
        c.text((x, 5.55), STRUT + date)
        c.text((x, 4.65), STRUT + a, color="mutedtext")
        c.text((x, 4.23), STRUT + b, color="mutedtext")
    dice = random.Random(5)
    for x0, much, words in ((0.4, 1, ("a lot of phosphorus:", "algae, then too little oxygen")), (7.1, 0, ("little phosphorus:", "light and oxygen reach the floor"))):
        w, top, low = 6.0, 3.3, 1.1
        c.path([(x0, top), (x0 + 0.7, low + 0.35), (x0 + 1.6, low), (x0 + w - 1.6, low), (x0 + w - 0.7, low + 0.35), (x0 + w, top)], closed=True, color="#0369A1", width=1.0,
               fill=tint("#0284C7", 0.8), layer=BACK)
        if much:
            c.path([(x0 + 0.02, top), (x0 + 0.3, top - 0.55), (x0 + w - 0.3, top - 0.55), (x0 + w - 0.02, top)], closed=True, color=None, fill=tint("#15803D", 0.5), layer=FILL)
        for _ in range(110 if much else 9):
            p = (x0 + 0.5 + dice.random() * (w - 1.0), top - 0.08 - dice.random() * (0.6 if much else 1.4))
            c.circle(p, 0.04, color="#15803D", fill="#15803D", width=0.2)
        fishes = [(x0 + 3.2, low + 0.17, -1)] if much else [(x0 + 1.9, 2.0, 1), (x0 + 3.6, 1.55, 1), (x0 + 4.3, 2.35, 1)]
        for u, v, up in fishes:
            c.path([(u, v), (u + 0.2, v + 0.13), (u + 0.5, v + 0.1), (u + 0.68, v), (u + 0.5, v - 0.1), (u + 0.2, v - 0.13)], closed=True, color="ink", width=0.7, fill="#C9CED6")
            c.path([(u, v), (u - 0.17, v + 0.13), (u - 0.17, v - 0.13)], closed=True, color="ink", width=0.7, fill="#C9CED6")
            if up < 0:
                for s in (1, -1):
                    c.segment((u + 0.47, v - 0.05 * s), (u + 0.57, v + 0.05 * s), width=0.6)
            else:
                c.circle((u + 0.53, v + 0.03), 0.02, color="ink", fill="ink")
        for j, t in enumerate(words):
            c.text((x0 + w / 2, 0.6 - 0.42 * j), STRUT + t)
