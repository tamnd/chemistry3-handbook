"""P8, Chapter 11, fig:dlv-walk. Minus grains go to the plus plate, and the ions of their clouds go the other way"""

from _p8_11 import BACK, BLUE, RED, WATER, arrow, clouded, grains, ion, page, sign, tint, words

from chb.figlib import figure


@figure("p8-11-grains-walk-in-a-field", size=(5.3, 2.2), kind="drawing",
     alt="A box of water between a minus plate at the left and a plus plate at the right. Three grains with minus charges move to the right. Around them small plus ions move to the left.")
def grains_walk_in_a_field(c):
    page(c, 5.3, 2.2)
    c.polygon([(1.0, 0.8), (12.4, 0.8), (12.4, 5.2), (1.0, 5.2)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
    for x, s, k in ((0.7, -1, BLUE), (12.4, 1, RED)):
        c.polygon([(x, 0.8), (x + 0.3, 0.8), (x + 0.3, 5.2), (x, 5.2)], fill=tint(k, 0.6), color=k, width=1.0)
        for j in range(4):
            sign(c, x + 0.15, 1.4 + 1.05 * j, s, 0.16, width=1.5)
    for x, y in ((3.0, 3.9), (6.6, 2.4), (8.7, 4.1)):
        clouded(c, x, y, 0.5, 0.4, n=7)
        arrow(c, (x + 0.95, y), (x + 1.9, y), "ink", 2.0)
        for a, b in ((-0.2, 0.75), (0.15, -0.75)):
            ion(c, x + a, y + b, 1, 0.13)
            arrow(c, (x + a - 0.2, y + b), (x + a - 0.75, y + b), RED, 1.0)
    words(c, 6.7, 0.35, "the grains walk to the plus side, the ions of the cloud to the minus side", size="small")
