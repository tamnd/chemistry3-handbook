"""F2, Chapter 4, fig:wei-card-behind. The same surface without and with a card, black below and white above."""

from _f2_04 import STEEL, WATER, tint
from _f2_04_glass import curve

from chb.figlib import WIDE, figure


@figure("f2-04-card-behind", size=(WIDE, 2.4), panels=2, cols=2, kind="apparatus",
        alt="A glass tube seen from the front. A: without a card the curve of the water is hard to see. B: behind the tube is a card, white above and "
            "black below. The edge of the black part is a little under the water surface, and the curve stands out as a dark line.")
def card_behind(a, b):
    R, y = 5.75, 12.0
    for c, card in ((a, False), (b, True)):
        c.view(-16, 16, 0, 25)
        if card:
            c.polygon([(-13, 1), (13, 1), (13, 24), (-13, 24)], fill="white", width=0.8)
            c.polygon([(-13, 1), (13, 1), (13, y - 1.2), (-13, y - 1.2)], fill="#33383D", width=0.8)
        c.polygon([(-R, 0), (R, 0), (R, 25), (-R, 25)], fill="white" if not card else None, color=None)
        top, low = curve(R, y, 2.6), curve(R, y - 0.75, 2.75)
        if card:
            c.polygon([(-R, 0), (R, 0), (R, y - 1.2), (-R, y - 1.2)], fill="#4A5560", color=None)
            c.path([(-R, y - 1.2), *curve(R, y, 2.6), (R, y - 1.2)], closed=True, color=None, fill=tint(WATER, 0.8))
            c.path(top + low[::-1], closed=True, color=None, fill="#33383D")
        else:
            c.path([(-R, 0), *top, (R, 0)], closed=True, color=None, fill=tint(WATER, 0.9))
            c.path(top, color=tint(WATER, 0.45), width=0.7)
        for i in range(1, 25):
            n = 5 if i % 5 == 0 else 2.6
            dark = card and i < y - 1.2
            c.segment((-R, i), (-R + n, i), width=0.7, color="white" if dark else (STEEL if i % 5 else "ink"))
        c.segment((-R, 0), (-R, 25), width=1.1, color="ink")
        c.segment((R, 0), (R, 25), width=1.1, color="ink")
    a.caption, b.caption = "no card", "with a card"
