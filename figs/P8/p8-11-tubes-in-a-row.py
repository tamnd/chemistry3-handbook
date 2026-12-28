"""P8, Chapter 11, fig:dlv-tubes. Six tubes with the same grains after a day, with more and more salt"""

from _p8_11 import BACK, FILL, MUD, WATER, page, tint, words

from chb.figlib import figure


@figure("p8-11-tubes-in-a-row", size=(5.3, 2.2), kind="drawing",
     alt="Six tubes in a row with 1, 10, 50, 100, 200 and 300 millimoles of salt in a litre. The first three are brown. The fourth is a little clearer at its top. The last two are clear, with mud at the bottom.")
def tubes_in_a_row(c):
    page(c, 5.3, 2.2)
    for k, (i, m) in enumerate(((1, 0), (10, 0), (50, 0), (100, 0.12), (200, 0.5), (300, 0.55))):
        x = 0.75 + 2.15 * k
        H = 3.7
        back = MUD if k < 4 else WATER
        y = 1.2
        c.path([(x, y + 4.0), (x, y + 0.35), (x + 0.12, y + 0.1), (x + 0.35, y), (x + 0.85, y), (x + 1.08, y + 0.1), (x + 1.2, y + 0.35), (x + 1.2, y + 4.0)], color="ink", width=1.4)
        c.polygon([(x, y + H), (x, y + 0.35), (x + 0.12, y + 0.1), (x + 0.35, y), (x + 0.85, y), (x + 1.08, y + 0.1), (x + 1.2, y + 0.35), (x + 1.2, y + H)], fill=tint(back, 0.45 if k < 3 else 0.55 if k == 3 else 0.88), color=None, width=0, layer=BACK)
        if m:
            c.polygon([(x, y + 0.2 + m), (x, y + 0.35), (x + 0.12, y + 0.1), (x + 0.35, y), (x + 0.85, y), (x + 1.08, y + 0.1), (x + 1.2, y + 0.35), (x + 1.2, y + 0.2 + m)], fill=tint(MUD, 0.2), color=None, width=0, layer=FILL)
        if k == 3:
            c.polygon([(x, y + H), (x, y + 3.2), (x + 1.2, y + 3.2), (x + 1.2, y + H)], fill=tint(MUD, 0.8), color=None, width=0, layer=FILL)
        words(c, x + 0.6, 0.75, f"{i}")
    words(c, 6.72, 0.25, "salt in mmol/L", size="small", colour="mutedtext")
