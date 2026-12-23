"""B1, Chapter 1, fig:cel-lab-water. A corner of the sheet of the lab in the size of the table: one circle of 17 mm and the molecules of
water as dots of 1.1 mm."""

from _b1 import STRUT, page
from _b1_01 import ACROSS, NEXT_WATER, WATER_WIDTH, WET, ball, bar, wet

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

W, H = 0.9 * FULL, 2.0
S = 0.4                                               # cm for 1 nm, as on the table
assert abs(WATER_WIDTH * S - 0.112) < 1e-9 and round(ACROSS * S * 10) == 17


@figure("b1-01-lab-water-between", size=(W, H), kind="particles",
        alt="The lower left corner of the sheet, 6 cm wide. One circle of 17 mm lies in it, and rows of blue dots of 1.1 mm fill all the paper around it. About fifteen dots in a row are as wide as the circle.")
def f(c):
    page(c, W, H)
    x, y, w, h = 0.06, 0.06, 6.0, 4.9
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="#EEF5FB", color=None, layer=BACK)
    p, r = (x + 2.75, y + 2.35), ACROSS / 2 * S
    wet(c, x, y, x + w, y + h, NEXT_WATER * S, [(*p, r)], part=WATER_WIDTH / NEXT_WATER)
    ball(c, *p, r)
    c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.6)
    u = 6.6
    ball(c, u + r, 3.9, r)
    c.text((u + 2 * r + 0.25, 4.1), STRUT + "a protein", pos="right", gap=0)
    c.text((u + 2 * r + 0.25, 3.65), STRUT + "17 mm, for 4.2 nm", pos="right", gap=0)
    c.circle((u + r, 2.2), WATER_WIDTH / 2 * S, fill=WET, color=None)
    c.text((u + 2 * r + 0.25, 2.4), STRUT + "a molecule of water", pos="right", gap=0)
    c.text((u + 2 * r + 0.25, 1.95), STRUT + "1.1 mm, for 0.28 nm", pos="right", gap=0)
    bar(c, u, 0.6, 1.0, "1 cm on the table")
