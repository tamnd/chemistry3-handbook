"""P2, Chapter 2, fig:sol-phone-colorimeter. The setup from above, and the picture that the phone takes."""

import math

from _p2_02 import CLEAR, dye_colour, glass
from _p2_02_light import A_STOCK, light, pixel

from chb.figlib import FULL, figure

WHITE = 0.80                             # the part of the full range that the white sheet gives behind plain water, a choice
SHARE = 0.10                             # 10 percent of the stock
PLAIN, BLUE = pixel(WHITE), pixel(WHITE * 10 ** (-A_STOCK * SHARE))
assert (PLAIN, BLUE) == (231, 139)
assert round(light(BLUE) / light(PLAIN), 2) == 0.32 and round(-math.log10(light(BLUE) / light(PLAIN)), 2) == 0.49


@figure("p2-02-phone-colorimeter", size=(FULL, 2.6), panels=2, kind="apparatus",
        alt="Left, from above: an open box with a lamp behind a white sheet of paper, two round glasses in front of the "
            "sheet, one with plain water and one with blue liquid, and a phone that sees both. Right: the picture on the "
            "phone. In the middle of each glass a small square is marked, with the red numbers 231 and 139.")
def phone_colorimeter(a, b):
    a.path([(4.2, -3.4), (0, -3.4), (0, 3.4), (4.2, 3.4)], width=1.6)
    a.path([(4.2, -3.4), (9.4, -3.4), (9.4, 3.4), (4.2, 3.4)], width=1.6)
    a.circle((1.0, 0), 0.42, width=0.8, fill="#F7E3A1")
    for turn in range(-60, 61, 30):
        t = math.radians(turn)
        a.segment((1.0 + 0.6 * math.cos(t), 0.6 * math.sin(t)), (1.0 + 1.0 * math.cos(t), 1.0 * math.sin(t)), color="#E0A100", width=0.9)
    a.path([(2.6, -2.8), (2.75, -2.8), (2.75, 2.8), (2.6, 2.8)], closed=True, width=0.6, fill="white")
    for y, colour in ((1.4, CLEAR), (-1.4, dye_colour(SHARE))):
        a.circle((4.4, y), 1.0, width=1.0, fill=colour)
        a.segment((2.75, y), (8.2, 0.12 * y), color="muted", width=0.5, dash="dashed")
    a.rounded_rect(8.2, -1.3, 8.6, 1.3, 0.12, width=0.9, fill="muted")
    a.text((1.1, -1.1), "lamp")
    a.text((6.0, 2.75), "plain water")
    a.text((5.9, -2.75), "blue water")
    a.text((8.45, 1.85), "phone")
    a.text((2.7, 3.95), "white paper")
    a.view(-0.3, 9.7, -4.0, 4.5)

    b.rounded_rect(0, 0, 9.2, 6.4, 0.5, width=1.4)
    for x, colour, number in ((1.1, CLEAR, PLAIN), (5.3, dye_colour(SHARE), BLUE)):
        glass(b, x, 0.9, 2.8, 4.2, 0.85, fill=colour)
        b.path([(x + 1.05, 2.3), (x + 1.75, 2.3), (x + 1.75, 3.0), (x + 1.05, 3.0)], closed=True, width=1.0, dash="solid")
        b.text((x + 1.4, 5.75), f"red {number}")
    b.view(-0.3, 9.5, -0.8, 7.7)
